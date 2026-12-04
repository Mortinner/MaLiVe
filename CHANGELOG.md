# Cambios

## 0.1.42
- `malive nvidia APP off` ahora quita también NVAPI. Antes el perfil de
  hardware lo activaba para todos los programas con tarjeta NVIDIA y el «off»
  solo quitaba CUDA/NVENC. NVAPI va ahora con el soporte NVIDIA de cada
  programa (activado por defecto, como hasta ahora).

## 0.1.41
- `malive proton use APP VERSIÓN` descarga la versión de GE-Proton si no
  estaba (por ejemplo una más antigua, como GE-Proton9-25, para un juego que
  solo funciona con ella). Al bajar de versión avisa de que Proton rehace sus
  propios archivos del contenedor y que los programas y sus datos se quedan.

## 0.1.40
- Battle.net salía en la barra de tareas como «Hearthstone»: el cliente de
  Battle.net que se abre al lanzar un juego se queda abierto (bandeja), y todo
  lo que se abre después pasa por él y hereda su identidad. Ahora, cuando un
  juego abre el lanzador, este se abre con la identidad del lanzador. Los
  juegos que abre el lanzador salen bajo su botón.

## 0.1.39
- Juegos de Battle.net con Battle.net cerrado: se abría Battle.net y el juego
  no llegaba a arrancar. Battle.net.exe abre el cliente y termina enseguida,
  así que MaLiVe dejaba de repetir la orden antes de que hubiera sesión. Ahora
  sigue repitiéndola (hasta 5 minutos) mientras el contenedor esté en marcha,
  hasta que el juego arranca.

## 0.1.38
- **Los juegos de Battle.net se abren desde el menú.** Los accesos que crea
  Battle.net (Hearthstone, Diablo IV…) solo abren Battle.net en la pestaña del
  juego y esperan a que pulses «Jugar», también en Windows. Ahora la entrada
  del menú abre el juego: si Battle.net no estaba abierto, lo abre (inicio de
  sesión, actualizaciones…) y repite la orden hasta que el juego arranca.
  Los juegos y su código salen del product.db de Battle.net, sin nada por juego.

## 0.1.37
- **Cada programa con su botón en la barra de tareas.** El Wine de Proton
  llama a todas sus ventanas «steam_app_<id>», y MaLiVe usaba el mismo id para
  todo, así que Plasma juntaba todos los programas (Battle.net, Rockstar,
  Armored Warfare…) en un solo botón con un solo icono. Ahora cada entrada del
  menú tiene su propio id, y el escritorio asocia cada ventana a su entrada.
  Los juegos que abre un lanzador comparten el botón del lanzador. Hay que
  cerrar y volver a abrir los programas que ya estuvieran abiertos.
- Descripciones de piezas de Windows que algunos .exe copian («ApiSet Stub
  DLL», en el lanzador de Rockstar) ya no se usan como nombre del programa;
  los contenedores que ya lo tenían toman el nombre de su programa.

## 0.1.36
- **Desinstalar funciona como en Windows.** «Desinstalar Diablo IV» desinstala
  solo Diablo IV, con su propio desinstalador (el que dejó en «Agregar o quitar
  programas» del registro del contenedor). Battle.net, Hearthstone y el resto
  se quedan. El contenedor solo se borra al desinstalar su último programa, y
  si reinstalas el lanzador vuelve al mismo contenedor, con tus juegos.
- Si un programa no dejó desinstalador, se quita del menú y sus archivos se
  quedan en el contenedor hasta que se desinstale el último.
- `malive remove APP` sigue borrando el contenedor entero de una vez.

## 0.1.35
- La confirmación de desinstalar aclara que lo que haya en tus carpetas y
  discos (D:, E:, M:, N:…), como un juego instalado en otro disco, no se toca.

## 0.1.34
- Nombres genéricos de Windows en los datos de versión («Microsoft® Windows®
  Operating System», que lleva el instalador de Rockstar) ya no se usan como
  nombre del programa: se toma el del fichero («Rockstar Games Launcher»).

## 0.1.33
- **Un .exe ya no se cuela en el contenedor de otro.** Los programas que no
  son instaladores se reconocían por su carpeta, así que el lanzador de
  Rockstar, descargado en la misma carpeta que el de Armored Warfare, se
  instaló dentro del contenedor de este. Ahora se reconocen por el fichero.
- `malive unlist APP "Nombre"`: quitar una entrada del menú sin desinstalar
  el programa.

## 0.1.32
- **Tiendas y lanzadores de juegos en Juegos** (Battle.net, Steam, Epic, EA
  app, Ubisoft Connect, GOG Galaxy, Riot, Rockstar, Wargaming, MY.GAMES,
  itch.io, Amazon Games, Bethesda, Xbox, Playnite…): por dentro son
  programas normales, sin pistas de juego, así que van en una relación corta
  de ejecutables y carpetas conocidos.
- `malive category APP Game|Multimedia|Graphics|Office|…|auto`: elegir a mano
  la sección del menú si la automática no acierta; se respeta al rehacer los
  accesos.

## 0.1.31
- **Los iconos viven dentro del contenedor, en `C:\\icons`** (idea de Marcos):
  al desinstalar un programa se borran con él y el contenedor queda
  autosuficiente. Los de versiones anteriores (`~/.local/share/malive/icons`)
  se mudan solos al actualizar.

## 0.1.30
- `malive refresh` (y cada actualización) rehacía los accesos sin buscar los
  iconos que faltaban; solo se buscaban al cerrar el programa. Ahora también.

## 0.1.29
- Más fuentes para encontrar el icono y la carpeta de instalación, por orden
  de fiabilidad y todas genéricas:
  - el registro de Windows, en «Desinstalar programas»: `DisplayIcon` (el
    icono) e `InstallLocation` (la carpeta), lo que anotan casi todos los
    instaladores;
  - los ajustes de los lanzadores Chromium/Electron (`Local Storage/leveldb`,
    donde Armored Warfare guarda la ruta de instalación elegida);
  - los ficheros de configuración y registros de texto en AppData (0.1.28).

## 0.1.28
- **Icono de lanzadores que instalan el juego donde dice el usuario.** El .exe
  del lanzador de Armored Warfare no trae icono; el juego deja `GameIcon.ico`
  en la carpeta elegida (`M:\\Games\\…`) y el lanzador anota esa ruta en sus
  registros. Si un acceso no tiene icono, MaLiVe lee los ficheros de texto que
  el programa escribe en su AppData (registros, configuración), saca las rutas
  de Windows, las traduce y busca `.ico` en ellas. Genérico: vale para
  cualquier lanzador que haga lo mismo. Se reintenta al cerrar el programa.
  (Pista de Marcos.)

## 0.1.27
- **Juegos en la sección Juegos del menú.** Si un programa no abre tipos de
  fichero y tiene pistas de juego (instalado en una carpeta «Games»,
  Steam/Epic, ejecutable de Unreal `-Shipping.exe`, o junto a ficheros de
  motores y SDK como Unity, CryEngine, Bink, FMOD, Wwise, PhysX, Steam, DLSS,
  EasyAntiCheat, BattlEye), va a Juegos en vez de a Utilidades.
- **Iconos que no salían:** si el icono que indica el acceso no se puede sacar
  (los .msi lo apuntan a veces a un fichero de `C:\\windows\\Installer`), se
  usa el del propio .exe o un .ico de su carpeta. `malive refresh` (y cada
  actualización) reintenta los que faltan.

## 0.1.26
- Accesos que el instalador deja en la carpeta del programa en vez de en el
  menú Inicio (el .msi de Armored Warfare crea `C:\\Games\\Armored
  Warfare.lnk`): ahora también se vigilan (dos niveles bajo `C:\\` y
  `Program Files`) y llegan al menú.

## 0.1.25
- **Lanzadores que no respondían a los clics** (Armored Warfare, hecho con
  CEF): GE-Proton activa Xalia, una capa para manejar lanzadores con mando
  pensada para la Steam Deck, que se quedaba con los clics. En escritorio no
  aporta nada: ahora va desactivada para todos (`PROTON_USE_XALIA=0`).
- **Aislamiento: unidades que dejaban ver toda la carpeta personal.** Proton
  crea una unidad S: para la carpeta «del juego» (acababa en `/home`) y
  winetricks puede dejar X: apuntando a `~`. Ahora S: no se crea
  (`PROTON_SET_GAME_DRIVE=0`) y, con el aislamiento, en cada arranque se quita
  cualquier letra que no sea de MaLiVe (C:, Z: y las suyas).

## 0.1.24
- **Lanzadores e instaladores web** (juegos como Armored Warfare, y en general
  los que descargan el programa y lo instalan con su propio .msi): no parecen
  instaladores, así que MaLiVe los trataba como portables y el juego instalado
  no llegaba al menú. Ahora también se vigila el menú Inicio al ejecutar un
  .exe cualquiera: si aparecen accesos, se crean sus entradas como en una
  instalación normal.

## 0.1.23
- **NVIDIA (CUDA, NVENC, OptiX) con lo que ya trae GE-Proton.** Los GE-Proton
  recientes incluyen las nvidia-libs de SveSop y las activan con
  `PROTON_NVIDIA_LIBS=1`; si no se pide, en cada arranque Proton borra las que
  pusiera otro, y por eso no llegaba a funcionar lo de la 0.1.18. Ahora, con
  tarjeta NVIDIA, MaLiVe se lo pide a Proton para todos los programas y no
  descarga ni enlaza nada. La descarga propia queda solo para un Proton que
  no las traiga.

## 0.1.22
- **Soporte de NVIDIA: se descargaba el paquete equivocado.** nvidia-libs
  publica dos (`-fakedll`, para integrarlo dentro de Wine, y el normal);
  MaLiVe cogía el primero, que tiene otra estructura. Ahora elige el normal.
- Una versión nueva de MaLiVe reintenta la descarga aunque fallara hace menos
  de un día (puede traer el arreglo, como esta).

## 0.1.21
- Si la descarga del soporte de NVIDIA falla, ya no se reintenta (con su
  ventana) en cada arranque de cada programa: como mucho una vez al día.
  `malive nvidia` muestra el último error y `malive nvidia update` reintenta
  en el momento. El registro anota qué paquete se bajó y qué contenía.

## 0.1.20
- **Plantillas de contenedor (idea de Marcos, al estilo VMware).** Un
  «Windows base» por versión de Proton con fuentes estándar, suavizado
  ClearType y Visual C++ 2015–2022, preparado una vez. Cada programa nuevo
  nace de él: se mueve una copia ya preparada (`Template_Mono_to_use.mlv`,
  instantáneo) y se prepara otra en segundo plano. Se acabaron las fuentes
  feas y los runtimes que faltan programa por programa.
- La plantilla se crea durante la instalación de MaLiVe (`malive setup`) y,
  con cada Proton nuevo, desde el temporizador; las de versiones viejas se
  borran. Si no la hay, el contenedor se crea como antes y se pide la
  plantilla para la próxima vez.
- `malive template status|build|rebuild|refill`.

## 0.1.19
- **Una configuración única para todo el equipo.** MaLiVe detecta el
  procesador, la memoria y las gráficas (fabricante, driver, si hay dos) y
  aplica lo mismo a todos los programas, como en Windows: nada por programa.
  - NVIDIA con driver propietario: CUDA, NVENC/NVDEC, OptiX y NVAPI para
    todos, automáticamente (antes había que activarlo por app).
  - Equipos con dos gráficas: se usa la dedicada (PRIME de NVIDIA o
    `DRI_PRIME` en AMD).
  - Se detecta en cada lanzamiento: si cambias de tarjeta, se adapta solo.
- El instalador muestra al final el equipo detectado, y `malive hardware` lo
  enseña cuando quieras. `malive setup` deja descargado nvidia-libs si hay
  tarjeta NVIDIA; el temporizador lo actualiza cada semana.
- `malive set nvidia auto|on|off` (por defecto `auto`). `malive nvidia APP off`
  queda solo como excepción para un programa concreto.
- La configuración guarda solo lo que cambias, para que las mejoras de los
  valores por defecto lleguen también a quien ya tenía MaLiVe.

## 0.1.18
- **NVIDIA: CUDA, NVENC/NVDEC y OptiX dentro de Proton** (experimental).
  Proton no trae los puentes que dan a los programas de Windows acceso a CUDA
  ni al codificador de vídeo de la tarjeta (Format Factory no ofrecía NVENC).
  `malive nvidia APP on` descarga una vez nvidia-libs (SveSop, LGPL), enlaza
  sus DLL en el entorno de esa app y activa también NVAPI. `off` devuelve las
  de Proton. Solo actúa si hay una tarjeta NVIDIA con el driver propietario;
  si la descarga falla, el programa arranca igual. Desactivado por defecto
  mientras se prueba (`malive set nvidia on` lo activa para todas).
- `malive nvidia` muestra la tarjeta, el driver, la versión de nvidia-libs y
  qué apps lo tienen activo; `malive nvidia update` baja la última versión.

## 0.1.17
- Los ajustes conocidos de un programa se aplican también a su instalador.
  Si al terminar se marca «Ejecutar Format Factory», el programa lo abre el
  instalador (no MaLiVe) y heredaba su entorno sin el ajuste: se quedaba en
  bucle sin ventana.

## 0.1.16
- **Format Factory arranca.** Con el motor de voz de Wine (SAPI) se quedaba
  en bucle al abrir, sin ventana. MaLiVe lleva ahora una lista de ajustes
  conocidos por programa y, para Format Factory, desactiva `sapi.dll`.
- **Ajustes por programa:** `malive dll APP sapi=d` (DLL desactivadas o
  cambiadas) y `malive env APP VAR=VALOR` (variables al lanzar, p. ej.
  `PROTON_ENABLE_NVAPI=1`). Se guardan en la app y se aplican siempre, también
  desde el menú; mandan sobre los ajustes conocidos.

## 0.1.15
- **Discos de datos y NAS como unidades de Windows.** Con el aislamiento, los
  programas solo veían C:, Documentos (D:) y Descargas (E:); un NAS o un
  segundo disco no aparecían en sus diálogos de abrir y guardar. Ahora MaLiVe
  da letra fija (M:, N:…) a los montajes de datos del equipo: NAS por
  CIFS/NFS (también con autofs), otros discos y USB en `/run/media`. Todo lo
  del sistema queda fuera. Las letras se recuerdan para que no cambien al
  conectar otro disco. Se puede desactivar con `malive set host-drives off`.
- Un fichero abierto desde uno de esos discos llega al programa por su unidad
  fija (`N:\Multimedia\…`) en vez de como `Y:`.

## 0.1.14
- **Complementos dentro de un programa.** Los instaladores de códecs,
  plugins o bibliotecas (LAV Filters, K-Lite, Visual C++, .NET, DirectX…) ya
  no se instalan como programa nuevo, sino dentro del programa que los
  necesita. Si no hay duda (un solo candidato abierto, o un único
  reproductor para los códecs) va directo; si hay varios, MaLiVe pregunta
  con el último usado marcado. Con un instalador desconocido no adivina:
  solo pregunta si hay algún programa de MaLiVe abierto.
- Nueva opción en **Abrir con** de los `.exe`/`.msi`: «MaLiVe: instalar
  dentro de un programa…», y `malive-run --into APP fichero.exe`.
- MaLiVe recuerda cuándo se usó cada programa por última vez.

## 0.1.13
- **Ficheros en un NAS o en otro disco.** Al abrir un fichero que está fuera
  de la carpeta personal (un NAS montado en `/mnt`, un disco en
  `/run/media`…), el programa recibía su ruta (`Y:\…`) pero no podía leerlo:
  el contenedor en el que corre Proton no veía esa carpeta. Ahora MaLiVe se
  la expone (`PRESSURE_VESSEL_FILESYSTEMS_RW`).
- **Sección del menú según el programa.** Ya no va todo a Utilidades: los
  reproductores de vídeo o audio van a Multimedia, los visores de imágenes a
  Gráficos, los compresores a Utilidades › Archivado y los editores de texto a
  Utilidades › Editor de texto, según los tipos de fichero que abre cada
  programa. Los accesos existentes se recolocan al actualizar.

## 0.1.12
- **«Abrir con».** Los programas instalados con MaLiVe aceptan ficheros: salen
  en «Abrir con» del gestor de archivos y se les puede arrastrar un fichero al
  icono. MaLiVe traduce la ruta de Linux a la de Windows
  (`~/Documentos/nota.txt` → `D:\nota.txt`); si el fichero está fuera de las
  carpetas compartidas, su carpeta se monta como `Y:`.
- Los tipos de fichero de cada programa se leen del registro de Windows de su
  entorno (las asociaciones que hizo su instalador) y se traducen a tipos de
  Linux: así el programa aparece directamente en la lista corta de «Abrir
  con» para esos ficheros.

## 0.1.11
- Arreglado de verdad (causa comprobada a mano en Plasma 6): crear o borrar
  un acceso y reconstruir el menú en el mismo instante no hace que Plasma
  lo redibuje, ni siquiera desde una terminal; repetirlo unos segundos
  después, sí. MaLiVe reconstruye al momento y programa dos
  reconstrucciones más, a los 5 y a los 30 segundos, con un temporizador
  de systemd que sobrevive al cierre de MaLiVe.

## 0.1.10
- Arreglado (tercer intento, esta vez con la causa confirmada en el código):
  los programas nuevos no aparecían en las categorías ni en «Todas las
  aplicaciones» de Plasma. A MaLiVe, lanzado desde Dolphin o desde el menú,
  le faltaba `XDG_MENU_PREFIX=plasma-`, así que `kbuildsycoca6` construía el
  menú con el fichero genérico en vez de `plasma-applications.menu`. Ahora
  reconstruye con el entorno completo de Plasma, igual que desde una
  terminal de la sesión.
- El registro anota el idioma, `XDG_MENU_PREFIX` y el escritorio usados.

## 0.1.9
- **MaLiVe en inglés.** Los diálogos, avisos, errores y comandos de MaLiVe
  salen en español si el sistema está en español y en inglés en cualquier
  otro caso, como ya hacía el asistente de instalación. Si MaLiVe se abre
  desde el menú o el temporizador sin el idioma de la sesión, lo toma del
  propio Plasma o GNOME. `MALIVE_LANG=es|en` lo fuerza.
- Los accesos del menú llevan sus textos en los dos idiomas (`Name[es]=…`).
- Las actualizaciones de MaLiVe se buscan **cada 3 horas** en vez de una vez
  al día. GE-Proton se sigue comprobando una vez por semana.

## 0.1.8
- Arreglado de verdad el menú de Plasma que no se actualizaba al instalar o
  desinstalar. Cuando MaLiVe se abre desde el menú (p. ej. «Desinstalar») o
  desde el temporizador, puede no recibir el idioma de la sesión, y la base
  de datos de programas que reconstruía era otra (`ksycoca6_en-POSIX_…`) en
  vez de la que lee Plasma (`ksycoca6_es_…`). Ahora usa el idioma y las
  carpetas del propio Plasma (o GNOME Shell) que está en marcha.
- El registro anota con qué idioma se reconstruyó el menú.

## 0.1.7
- Arreglado: en Plasma, los programas recién instalados no aparecían en
  «Todas las aplicaciones» (sí en el buscador) y los desinstalados seguían
  en la lista. MaLiVe ahora reconstruye por completo la base de datos de
  programas del escritorio (`kbuildsycoca6 --noincremental`), que es lo que
  hace que el menú se redibuje.

## 0.1.6
- Los programas que se abren solos al terminar la instalación («Ejecutar
  Notepad++») ya no retrasan su acceso: MaLiVe vigila el menú Inicio de
  Windows mientras dura la instalación y crea cada acceso en cuanto aparece.
- Arreglado: Notepad++ (y otros) no se abría desde el menú por un carácter
  nulo en los argumentos de su acceso directo («embedded null byte»). También
  se corrige en las apps ya instaladas.
- El registro anota cómo se ha refrescado el menú del escritorio, para
  diagnosticar los casos en que Plasma no muestra un programa nuevo.
- El asistente de instalación habla español o inglés según el idioma del
  sistema (inglés para cualquier idioma que no sea español).
- Si el idioma del sistema no está bien configurado, las ventanas del
  asistente ya no se descuadran.
- Capturas del asistente en el README (inglés y español).

## 0.1.5
- **Actualizaciones automáticas.** MaLiVe busca cada día una versión nueva en
  GitHub, la descarga, comprueba su SHA-256, la prueba y la instala sola; si
  algo falla, vuelve a la anterior. Después avisa con una notificación. Si la
  versión nueva necesita instalar software del sistema, avisa y ofrece abrir
  el asistente. Se desactiva con `malive set auto-update off`.
- Nuevos comandos: `malive update` (actualizar ahora) y `malive update --check`.
- El temporizador semanal de GE-Proton pasa a ser uno diario (`malive-auto`)
  que se encarga de MaLiVe y, una vez por semana, de GE-Proton.
- Las notificaciones ya no se pierden cuando MaLiVe termina justo después.
- Licencia GPL-3.0.
- README en inglés (`README.md`) y en español (`README.es.md`).

## 0.1.4
- El menú de Plasma se actualiza al instalar o desinstalar (antes podían
  quedar entradas de programas ya desinstalados).
- Los nombres de los programas se guardan sin versión ni arquitectura
  («PuTTY release 0.85 (64-bit)» → «PuTTY»), así que instalar una versión
  nueva reutiliza el mismo entorno.
- El asistente detecta si es una actualización («de la 0.1.3 a la 0.1.4»).
- El zip se extrae en una carpeta con la versión (`malive-0.1.4`).

## 0.1.3
- «Desinstalar» en el clic derecho de cada programa en el menú.
- `malive refresh` regenera los accesos del menú.

## 0.1.2
- Asistente de instalación con ventanas en la terminal; si se abre con doble
  clic sin terminal, se abre solo en una.

## 0.1.1
- El instalador detecta e instala el software que falta (con permiso).
- `malive setup` deja GE-Proton y el runtime preparados.

## 0.1.0
- Primera versión: doble clic en .exe, .msi y .lnk; un entorno por
  programa con GE-Proton fijado; accesos en el menú con icono; aislamiento
  de la unidad Z:.
