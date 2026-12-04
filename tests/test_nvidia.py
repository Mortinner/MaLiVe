"""Soporte de NVIDIA (nvidia-libs de SveSop) dentro de los entornos."""

import io
import json
import shutil
import tarfile
from pathlib import Path

import pytest

from conftest import FIX
from malive import cli, config, nvidia, runner


def _fake_libs(root: Path) -> Path:
    d = root / "v9.9.9"
    for n in nvidia.DLLS:
        (d / "x64").mkdir(parents=True, exist_ok=True)
        (d / "x64" / f"{n}.dll").write_bytes(b"\x7fELF " + n.encode())
    return d


def _app(env):
    setup = env.downloads / "TestApp-2.1.0-x64-setup.exe"
    shutil.copy(FIX / "TestApp-2.1.0-x64-setup.exe", setup)
    runner.main([str(setup)])
    return config.all_apps()[0]


@pytest.fixture
def gpu(monkeypatch):
    monkeypatch.setattr(nvidia, "gpu_present", lambda: True)

    def fake_download(on_progress=None):
        d = _fake_libs(nvidia.libs_root())
        nvidia._set_current(d.name)
        return d
    monkeypatch.setattr(nvidia, "download", fake_download)


def test_auto_on_with_gpu_and_global_off(env, gpu):
    """Con tarjeta NVIDIA, todos los programas lo tienen sin configurar nada."""
    app = _app(env)
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    assert "nvcuda=n" in env.calls()[-1]["dlls"]
    assert cli.main(["set", "nvidia", "off"]) == 0
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    assert "nvcuda" not in env.calls()[-1]["dlls"]


def test_on_links_dlls_and_sets_overrides(env, gpu):
    app = _app(env)
    assert cli.main(["nvidia", app.id, "on"]) == 0
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    call = env.calls()[-1]
    libs = nvidia.installed()
    assert libs is not None
    assert call["nvcuda"] == str(libs / "x64" / "nvcuda.dll")
    assert "nvcuda=n" in call["dlls"] and "nvencodeapi64=n" in call["dlls"]
    assert call["nvapi"] == "1"
    s32 = app.prefix_path / "drive_c/windows/system32"
    assert (s32 / f"nvcuda.dll{nvidia.BACKUP_SUFFIX}").read_bytes() == b"MZ proton nvcuda"

    # Desactivar devuelve la DLL de Proton
    assert cli.main(["nvidia", app.id, "off"]) == 0
    assert (s32 / "nvcuda.dll").read_bytes() == b"MZ proton nvcuda"
    assert not (s32 / f"nvcuda.dll{nvidia.BACKUP_SUFFIX}").exists()
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    assert "nvcuda" not in env.calls()[-1]["dlls"]


def test_no_gpu_no_effect(env, monkeypatch):
    monkeypatch.setattr(nvidia, "gpu_present", lambda: False)
    app = _app(env)
    cli.main(["nvidia", app.id, "on"])
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    assert "nvcuda" not in env.calls()[-1]["dlls"]


def test_download_failure_does_not_block_nor_retry_every_launch(env, monkeypatch):
    monkeypatch.setattr(nvidia, "gpu_present", lambda: True)
    tries = []

    def boom(on_progress=None):
        tries.append(1)
        raise nvidia.NvidiaError("sin red")
    monkeypatch.setattr(nvidia, "download", boom)
    app = _app(env)
    cli.main(["nvidia", app.id, "on"])
    for _ in range(3):
        assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
        assert "nvcuda" not in env.calls()[-1]["dlls"]
    assert len(tries) == 1  # un intento; los siguientes arranques no reintentan
    assert nvidia.last_failure()["error"] == "sin red"
    # Pasado un día, se reintenta
    f = nvidia.last_failure()
    f["time"] -= nvidia.RETRY_AFTER + 1
    nvidia._failure_file().write_text(json.dumps(f))
    runner.main(["--app", app.id, "--entry", app.entries[0].id])
    assert len(tries) == 2


def test_global_on_without_auto_detection(env, gpu):
    app = _app(env)
    assert cli.main(["set", "nvidia", "on"]) == 0
    assert config.load_global()["nvidia_mode"] == "on"
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    assert "nvcuda=n" in env.calls()[-1]["dlls"]


def test_download_real_flow(env, monkeypatch):
    """download() con la API de GitHub simulada: elige el paquete, verifica y extrae."""
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:xz") as tf:
        for n in nvidia.DLLS:
            data = b"ELF " + n.encode()
            ti = tarfile.TarInfo(f"nvidia-libs-v1.0.5/x64/{n}.dll")
            ti.size = len(data)
            tf.addfile(ti, io.BytesIO(data))
    blob = buf.getvalue()
    import hashlib
    api = {"tag_name": "v1.0.5", "assets": [
        {"name": "nvidia-libs-v1.0.5-fakedll.tar.xz", "browser_download_url": "https://x/fake"},
        {"name": "nvcuda-32bit.tar.xz", "browser_download_url": "https://x/32"},
        {"name": "nvidia-libs-v1.0.5.tar.xz", "browser_download_url": "https://x/main",
         "digest": "sha256:" + hashlib.sha256(blob).hexdigest()},
    ]}

    class Resp(io.BytesIO):
        headers = {}

        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def fake_get(url, timeout=30):
        assert url in (nvidia.GITHUB_LATEST, "https://x/main"), url  # nunca el fakedll ni el de 32 bits
        return Resp(json.dumps(api).encode() if url == nvidia.GITHUB_LATEST else blob)
    monkeypatch.setattr(nvidia, "_http_get", fake_get)
    d = nvidia.download()
    assert d.name == "v1.0.5" and nvidia.installed() == d

    # Suma mal → se descarta
    api["tag_name"] = "v1.0.6"
    next(a for a in api["assets"] if a["browser_download_url"] == "https://x/main")["digest"] = "sha256:" + "0" * 64
    with pytest.raises(nvidia.NvidiaError):
        nvidia.download()
    assert nvidia.installed() == d


def test_proton_with_builtin_nvidia_libs_is_used(env, monkeypatch):
    """GE-Proton reciente trae nvidia-libs: se activa con PROTON_NVIDIA_LIBS=1 y
    no se descarga ni se enlaza nada (Proton borraría nuestros enlaces)."""
    from malive import proton
    monkeypatch.setattr(nvidia, "gpu_present", lambda: True)
    (proton.path_of("GE-Proton10-1") / "files/lib/wine/nvidia-libs").mkdir(parents=True)
    downloads = []
    monkeypatch.setattr(nvidia, "download", lambda on_progress=None: downloads.append(1))
    app = _app(env)
    assert runner.main(["--app", app.id, "--entry", app.entries[0].id]) == 0
    call = env.calls()[-1]
    assert call["nvlibs"] == "1" and call["nvapi"] == "1"
    assert "nvcuda" not in call["dlls"]
    assert not downloads
    s32 = app.prefix_path / "drive_c/windows/system32"
    assert not (s32 / "nvcuda.dll").is_symlink()


def test_nvidia_off_also_turns_off_nvapi(env, monkeypatch):
    """`malive nvidia APP off` quita también NVAPI (Armored Warfare se cerraba
    en el garaje por su camino de NVIDIA y el «off» no lo evitaba)."""
    from malive import config, prefix as pfx
    monkeypatch.setattr(nvidia, "gpu_present", lambda: True)
    monkeypatch.delenv("PROTON_ENABLE_NVAPI", raising=False)
    app = config.App(id="aw", name="AW", kind="installed", prefix=str(env.tmp / "pfx-aw"),
                     proton="GE-Proton10-1", nvidia=False)
    e = {"PROTON_ENABLE_NVAPI": "1"}
    pfx.setup_nvidia(app, config.load_global(), e)
    assert "PROTON_ENABLE_NVAPI" not in e
