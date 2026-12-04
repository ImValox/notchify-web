LANGS = ["fr", "en", "de", "es", "ja", "zh-Hans"]
NAMES = {"fr": "Français", "en": "English", "de": "Deutsch", "es": "Español", "ja": "日本語", "zh-Hans": "简体中文"}
MAIL = '<a href="mailto:imvalox.off@gmail.com">imvalox.off@gmail.com</a>'

S = {}
def k(key, fr, en, de, es, ja, zh):
    S[key] = {"fr": fr, "en": en, "de": de, "es": es, "ja": ja, "zh-Hans": zh}

# ---------- META / NAV ----------
k("meta.title",
  "Notchify — L'encoche de votre Mac, enfin utile",
  "Notchify — Your Mac's notch, finally useful",
  "Notchify — Die Notch deines Mac, endlich nützlich",
  "Notchify — El notch de tu Mac, por fin útil",
  "Notchify — Mac のノッチを、もっと便利に",
  "Notchify — 让 Mac 的刘海真正有用")
k("meta.desc",
  "Notchify transforme le haut de l'écran de votre Mac en Dynamic Island : musique, calendrier, téléchargements, presse-papier, système, minuteur et compagnons animés. 100 % natif, 100 % local.",
  "Notchify turns the top of your Mac's screen into a Dynamic Island: music, calendar, downloads, clipboard, system stats, timer and animated companions. 100% native, 100% local.",
  "Notchify verwandelt den oberen Bildschirmrand deines Mac in eine Dynamic Island: Musik, Kalender, Downloads, Zwischenablage, System, Timer und animierte Begleiter. 100 % nativ, 100 % lokal.",
  "Notchify convierte la parte superior de la pantalla de tu Mac en una Dynamic Island: música, calendario, descargas, portapapeles, sistema, temporizador y compañeros animados. 100 % nativo, 100 % local.",
  "Notchify は Mac の画面上部を Dynamic Island に変えます。音楽、カレンダー、ダウンロード、クリップボード、システム、タイマー、そして動くコンパニオン。100% ネイティブ、100% ローカル。",
  "Notchify 把 Mac 屏幕顶部变成灵动岛：音乐、日历、下载、剪贴板、系统、计时器和会动的小伙伴。100% 原生，100% 本地。")
k("nav.features", "Fonctionnalités", "Features", "Funktionen", "Funciones", "機能", "功能")
k("nav.companions", "Compagnons", "Companions", "Begleiter", "Compañeros", "コンパニオン", "小伙伴")
k("nav.privacy", "Confidentialité", "Privacy", "Datenschutz", "Privacidad", "プライバシー", "隐私")
k("nav.support", "Support", "Support", "Support", "Soporte", "サポート", "支持")
k("nav.lang", "Langue", "Language", "Sprache", "Idioma", "言語", "语言")
k("cta.store",
  "Bientôt sur le Mac App Store", "Coming soon to the Mac App Store", "Bald im Mac App Store",
  "Muy pronto en la Mac App Store", "Mac App Store で近日公開", "即将登陆 Mac App Store")
k("cta.discover", "Voir les fonctionnalités", "See the features", "Funktionen ansehen", "Ver las funciones", "機能を見る", "查看功能")

# ---------- HERO ----------
k("hero.eyebrow",
  "macOS 14 Sonoma et ultérieur · avec ou sans encoche",
  "macOS 14 Sonoma or later · with or without a notch",
  "macOS 14 Sonoma oder neuer · mit oder ohne Notch",
  "macOS 14 Sonoma o posterior · con o sin notch",
  "macOS 14 Sonoma 以降 · ノッチの有無を問わず",
  "macOS 14 Sonoma 及更高版本 · 有无刘海皆可")
k("hero.title1", "L'encoche de votre Mac,", "Your Mac's notch,", "Die Notch deines Mac,", "El notch de tu Mac,", "Mac のノッチを、", "让 Mac 的刘海")
k("hero.title2", "enfin utile.", "finally useful.", "endlich nützlich.", "por fin útil.", "もっと便利に。", "真正有用。")
k("hero.lead",
  "Une petite île vivante en haut de l'écran. Elle affiche ce qui compte, s'ouvre au survol et s'efface quand vous n'en avez pas besoin.",
  "A small, living island at the top of your screen. It shows what matters, opens on hover and steps aside when you don't need it.",
  "Eine kleine, lebendige Insel am oberen Bildschirmrand. Sie zeigt, was zählt, öffnet sich beim Darüberfahren und verschwindet, wenn du sie nicht brauchst.",
  "Una pequeña isla viva en la parte superior de la pantalla. Muestra lo importante, se abre al pasar el ratón y desaparece cuando no la necesitas.",
  "画面上部に浮かぶ小さな島。大事な情報だけを表示し、ポインタを乗せると開き、必要ないときは目立ちません。",
  "屏幕顶部一座灵动的小岛。只显示重要的信息，鼠标悬停即展开，不需要时便悄然隐去。")
k("pill.music", "Musique", "Music", "Musik", "Música", "音楽", "音乐")
k("pill.download", "Téléchargement", "Download", "Download", "Descarga", "ダウンロード", "下载")
k("pill.idle", "Au repos", "Idle", "Im Ruhezustand", "En reposo", "待機中", "空闲时")

# ---------- FEATURES ----------
k("feat.title",
  "Tout ce qu'il vous faut, en haut de l'écran",
  "Everything you need, at the top of your screen",
  "Alles, was du brauchst, oben auf dem Bildschirm",
  "Todo lo que necesitas, en la parte superior de la pantalla",
  "必要なものを、画面のいちばん上に",
  "你需要的一切，都在屏幕顶部")
k("feat.lead",
  "Chaque module lit les vraies données de votre Mac. Activez seulement ceux qui vous servent.",
  "Every module reads real data from your Mac. Turn on only the ones you use.",
  "Jedes Modul nutzt echte Daten deines Mac. Aktiviere nur die, die du brauchst.",
  "Cada módulo usa los datos reales de tu Mac. Activa solo los que te sirvan.",
  "各モジュールは Mac の実際のデータを表示します。使うものだけをオンにできます。",
  "每个模块都读取 Mac 的真实数据。只开启你需要的模块即可。")
k("f.play.tag", "Lecture", "Now Playing", "Wiedergabe", "Reproducción", "再生中", "播放")
k("f.play.title", "Votre musique d'un coup d'œil", "Your music at a glance", "Deine Musik auf einen Blick", "Tu música de un vistazo", "音楽をひと目で", "音乐一目了然")
k("f.play.text",
  "Pochette, titre, artiste et app source détectée (Musique, Spotify, Safari, Chrome, Arc…). Progression déplaçable, commandes et halo assorti à la pochette.",
  "Artwork, title, artist and the source app, detected automatically (Music, Spotify, Safari, Chrome, Arc…). Scrubbable progress, controls and a glow that matches the artwork.",
  "Cover, Titel, Interpret und die erkannte Quell-App (Musik, Spotify, Safari, Chrome, Arc …). Verschiebbarer Fortschritt, Steuerung und ein zum Cover passender Schein.",
  "Carátula, título, artista y la app de origen detectada (Música, Spotify, Safari, Chrome, Arc…). Progreso desplazable, controles y un halo a juego con la carátula.",
  "アートワーク、曲名、アーティスト、再生元アプリを自動検出（ミュージック、Spotify、Safari、Chrome、Arc など）。シーク可能な再生バー、操作ボタン、アートワークに合わせた光彩。",
  "封面、歌名、艺人，并自动识别播放来源（音乐、Spotify、Safari、Chrome、Arc 等）。可拖动的进度条、播放控制，以及与封面相配的光晕。")
k("f.cal.tag", "Calendrier et rappels", "Calendar & Reminders", "Kalender & Erinnerungen", "Calendario y recordatorios", "カレンダーとリマインダー", "日历与提醒事项")
k("f.cal.title", "Votre journée, sans ouvrir Calendrier", "Your day, without opening Calendar", "Dein Tag, ohne Kalender zu öffnen", "Tu día, sin abrir Calendario", "カレンダーを開かずに今日を確認", "无需打开日历，掌握今天")
k("f.cal.text",
  "Les 7 prochains jours, les événements du jour et vos rappels à cocher. Un bouton visio apparaît quand une réunion commence.",
  "The next 7 days, today's events and reminders you can tick off. A video button appears when a meeting starts.",
  "Die nächsten 7 Tage, heutige Termine und abhakbare Erinnerungen. Ein Video-Button erscheint, wenn ein Meeting beginnt.",
  "Los próximos 7 días, los eventos de hoy y recordatorios que puedes marcar. Aparece un botón de vídeo cuando empieza una reunión.",
  "今後 7 日間、今日の予定、完了にできるリマインダー。会議が始まるとビデオ通話ボタンが表示されます。",
  "未来 7 天、今日日程和可勾选的提醒事项。会议开始时会出现视频会议按钮。")
k("f.shelf.tag", "Étagère et téléchargements", "Shelf & Downloads", "Ablage & Downloads", "Estante y descargas", "シェルフとダウンロード", "文件架与下载")
k("f.shelf.title", "Un vide-poche pour vos fichiers", "A drop zone for your files", "Eine Ablage für deine Dateien", "Una bandeja para tus archivos", "ファイルの一時置き場", "文件的临时收纳处")
k("f.shelf.text",
  "Déposez des fichiers sur le notch, reprenez-les ailleurs ou envoyez-les par AirDrop. Les téléchargements en cours s'y affichent avec débit et temps restant.",
  "Drop files on the notch, drag them out elsewhere or send them with AirDrop. Downloads in progress show up with speed and time left.",
  "Zieh Dateien auf die Notch, nimm sie woanders wieder heraus oder sende sie per AirDrop. Laufende Downloads erscheinen mit Tempo und Restzeit.",
  "Suelta archivos en el notch, arrástralos a otro sitio o envíalos por AirDrop. Las descargas en curso aparecen con velocidad y tiempo restante.",
  "ファイルをノッチにドロップし、別の場所へドラッグしたり AirDrop で送ったり。進行中のダウンロードは速度と残り時間付きで表示されます。",
  "把文件拖到刘海上，再拖到别处或通过隔空投送发送。正在进行的下载会显示速度和剩余时间。")

k("s.clip.t", "Presse-papier", "Clipboard", "Zwischenablage", "Portapapeles", "クリップボード", "剪贴板")
k("s.clip.d", "Historique avec texte reconnu dans les images (OCR).", "History with text recognized in images (OCR).", "Verlauf mit Texterkennung in Bildern (OCR).", "Historial con texto reconocido en imágenes (OCR).", "画像内の文字も認識する履歴（OCR）。", "历史记录，可识别图片中的文字（OCR）。")
k("s.sys.t", "Système", "System", "System", "Sistema", "システム", "系统")
k("s.sys.d", "CPU, mémoire, réseau, batterie et disque en direct.", "Live CPU, memory, network, battery and disk.", "CPU, Speicher, Netzwerk, Akku und Festplatte live.", "CPU, memoria, red, batería y disco en directo.", "CPU、メモリ、ネットワーク、バッテリー、ディスクをリアルタイムで。", "实时显示 CPU、内存、网络、电池和磁盘。")
k("s.timer.t", "Minuteur", "Timer", "Timer", "Temporizador", "タイマー", "计时器")
k("s.timer.d", "Minuteur, chronomètre et Pomodoro.", "Timer, stopwatch, and Pomodoro.", "Timer, Stoppuhr und Pomodoro.", "Temporizador, cronómetro y Pomodoro.", "タイマー、ストップウォッチ、ポモドーロ。", "计时器、秒表与番茄钟。")
k("s.agents.t", "Agents IA", "AI Agents", "KI-Agenten", "Agentes de IA", "AI エージェント", "AI 代理")
k("s.agents.d", "Suivez Claude Code, Codex et Antigravity en local.", "Follow Claude Code, Codex and Antigravity locally.", "Claude Code, Codex und Antigravity lokal verfolgen.", "Sigue Claude Code, Codex y Antigravity en local.", "Claude Code、Codex、Antigravity をローカルで追跡。", "在本地跟踪 Claude Code、Codex 和 Antigravity。")
k("s.mixer.t", "Mixeur audio", "Audio Mixer", "Audiomixer", "Mezclador de audio", "オーディオミキサー", "音频混音器")
k("s.mixer.d", "Le volume de chaque app, séparément.", "Set the volume of each app separately.", "Die Lautstärke jeder App einzeln.", "El volumen de cada app, por separado.", "アプリごとに音量を調整。", "分别调节每个应用的音量。")
k("s.weather.t", "Météo", "Weather", "Wetter", "Tiempo", "天気", "天气")
k("s.weather.d", "Météo de votre ville, arrondie à environ 1 km.", "Local weather, rounded to ~1 km for privacy.", "Lokales Wetter, auf ca. 1 km gerundet.", "Tiempo de tu ciudad, redondeado a ~1 km.", "現在地の天気（約1km単位に丸めて取得）。", "本地天气（位置精度四舍五入至约 1 公里）。")
k("s.mirror.t", "Miroir", "Mirror", "Spiegel", "Espejo", "ミラー", "镜像")
k("s.mirror.d", "Un coup d'œil caméra avant un appel.", "A quick camera check before a call.", "Ein kurzer Kamerablick vor einem Anruf.", "Un vistazo a la cámara antes de una llamada.", "通話前にカメラで身だしなみチェック。", "通话前用摄像头快速照照镜子。")
k("s.custom.t", "Sur mesure", "Your way", "Nach Maß", "A tu medida", "自分好みに", "随心定制")
k("s.custom.d", "Modules, délai d'ouverture, haptique, lancement auto.", "Modules, open delay, haptics, launch at login.", "Module, Öffnungsverzögerung, Haptik, Autostart.", "Módulos, retardo de apertura, háptica, inicio automático.", "モジュール、開く速さ、触覚フィードバック、ログイン時起動。", "模块、展开延迟、触感反馈、登录时启动。")

# ---------- COMPANIONS ----------
k("comp.tag", "Nouveau", "New", "Neu", "Nuevo", "新機能", "新功能")
k("comp.title", "Un petit compagnon dans votre encoche", "A little companion in your notch", "Ein kleiner Begleiter in deiner Notch", "Un pequeño compañero en tu notch", "ノッチに小さな相棒を", "刘海里的小伙伴")
k("comp.text",
  "Quand rien ne joue, un compagnon en pixel art s'installe. Il dort, se réveille au survol et vit au rythme de votre Mac : son énergie suit la batterie, son agitation le processeur, sa bonne humeur la musique écoutée.",
  "When nothing is playing, a pixel-art companion moves in. It sleeps, wakes up on hover and lives at your Mac's pace: its energy follows the battery, its restlessness the CPU, its mood the music you play.",
  "Wenn nichts läuft, zieht ein Pixel-Art-Begleiter ein. Er schläft, wacht beim Darüberfahren auf und lebt im Takt deines Mac: Energie folgt dem Akku, Unruhe der CPU, gute Laune der gehörten Musik.",
  "Cuando no suena nada, se instala un compañero en pixel art. Duerme, se despierta al pasar el ratón y vive al ritmo de tu Mac: su energía sigue la batería, su agitación la CPU, su buen humor la música que escuchas.",
  "何も再生していないときは、ピクセルアートの相棒が住み着きます。眠ったり、ポインタで目を覚ましたり。元気はバッテリー、そわそわは CPU、ご機嫌は聴いた音楽に合わせて変わります。",
  "没有播放内容时，一个像素风小伙伴就会入住。它会睡觉、在鼠标悬停时醒来，并随 Mac 的节奏生活：精力跟随电池，躁动跟随 CPU，好心情跟随你听的音乐。")
k("comp.li1", "Chat et renard inclus", "Cat and fox included", "Katze und Fuchs inklusive", "Gato y zorro incluidos", "ネコとキツネは無料", "猫和狐狸免费附带")
k("comp.li2",
  "Chien, hamster, plante, poulpe, fantôme et robot dans le Pack Compagnon",
  "Dog, hamster, plant, octopus, ghost and robot in the Companion Pack",
  "Hund, Hamster, Pflanze, Krake, Geist und Roboter im Begleiter-Paket",
  "Perro, hámster, planta, pulpo, fantasma y robot en el Pack de compañeros",
  "イヌ、ハムスター、植物、タコ、おばけ、ロボットはコンパニオンパックで",
  "狗、仓鼠、植物、章鱼、幽灵和机器人在伙伴包中")

# ---------- TRUST ----------
k("t.priv.t", "100 % local, zéro pistage", "100% local, zero tracking", "100 % lokal, kein Tracking", "100 % local, cero rastreo", "100% ローカル、トラッキングなし", "100% 本地，零追踪")
k("t.priv.d",
  "Pas de compte, pas de pub, pas d'analytics. Vos données ne quittent jamais votre Mac.",
  "No account, no ads, no analytics. Your data never leaves your Mac.",
  "Kein Konto, keine Werbung, keine Analyse. Deine Daten verlassen nie deinen Mac.",
  "Sin cuenta, sin anuncios, sin analíticas. Tus datos nunca salen de tu Mac.",
  "アカウント不要、広告なし、解析なし。データが Mac の外に出ることはありません。",
  "无需账户，无广告，无分析。你的数据从不离开你的 Mac。")
k("t.priv.link", "Politique de confidentialité", "Privacy Policy", "Datenschutzerklärung", "Política de privacidad", "プライバシーポリシー", "隐私政策")
k("t.native.t", "Natif et léger", "Native and light", "Nativ und leicht", "Nativo y ligero", "ネイティブで軽快", "原生且轻量")
k("t.native.d",
  "Swift, SwiftUI et AppKit, sans dépendance. Sur tous les Spaces et en plein écran.",
  "Swift, SwiftUI and AppKit, no dependencies. On every Space and in full screen.",
  "Swift, SwiftUI und AppKit, ohne Abhängigkeiten. Auf allen Spaces und im Vollbild.",
  "Swift, SwiftUI y AppKit, sin dependencias. En todos los Spaces y a pantalla completa.",
  "Swift、SwiftUI、AppKit で構築、外部依存なし。すべての操作スペースとフルスクリーンで動作。",
  "基于 Swift、SwiftUI 和 AppKit，无第三方依赖。支持所有空间和全屏模式。")
k("t.any.t", "Tous les Mac", "Every Mac", "Jeder Mac", "Todos los Mac", "すべての Mac で", "适用于所有 Mac")
k("t.any.d",
  "S'aligne sur l'encoche des MacBook récents et crée la sienne sur les autres écrans.",
  "Fits the notch on recent MacBooks and draws its own on other displays.",
  "Passt sich der Notch neuer MacBooks an und zeichnet auf anderen Displays eine eigene.",
  "Se ajusta al notch de los MacBook recientes y dibuja el suyo en otras pantallas.",
  "最新 MacBook のノッチにぴったり合わせ、ほかのディスプレイでは独自のノッチを表示します。",
  "贴合新款 MacBook 的刘海，在其他屏幕上则绘制自己的刘海。")

# ---------- FAQ ----------
k("faq.title", "Questions fréquentes", "FAQ", "Häufige Fragen", "Preguntas frecuentes", "よくある質問", "常见问题")
k("faq.q1", "Mon Mac n'a pas d'encoche, ça marche ?", "My Mac has no notch. Does it work?", "Mein Mac hat keine Notch. Funktioniert es?", "Mi Mac no tiene notch, ¿funciona?", "ノッチのない Mac でも使えますか？", "我的 Mac 没有刘海，能用吗？")
k("faq.a1",
  "Oui. Sur un Mac sans encoche ou un écran externe, Notchify dessine sa propre pilule en haut au centre.",
  "Yes. On a Mac without a notch or on an external display, Notchify draws its own pill at the top center.",
  "Ja. Auf einem Mac ohne Notch oder einem externen Display zeichnet Notchify oben mittig eine eigene Pille.",
  "Sí. En un Mac sin notch o en una pantalla externa, Notchify dibuja su propia píldora arriba en el centro.",
  "はい。ノッチのない Mac や外部ディスプレイでは、画面上部中央に独自のピルを表示します。",
  "可以。在没有刘海的 Mac 或外接显示器上，Notchify 会在顶部中央绘制自己的胶囊。")
k("faq.q2", "Quelle version de macOS faut-il ?", "Which macOS version do I need?", "Welche macOS-Version brauche ich?", "¿Qué versión de macOS necesito?", "必要な macOS のバージョンは？", "需要哪个版本的 macOS？")
k("faq.a2",
  "macOS 14 Sonoma ou ultérieur. Le mixeur audio par application demande macOS 14.2 ou plus récent.",
  "macOS 14 Sonoma or later. The per-app audio mixer requires macOS 14.2 or later.",
  "macOS 14 Sonoma oder neuer. Der App-Audiomixer benötigt macOS 14.2 oder neuer.",
  "macOS 14 Sonoma o posterior. El mezclador de audio por app requiere macOS 14.2 o posterior.",
  "macOS 14 Sonoma 以降。アプリ別オーディオミキサーには macOS 14.2 以降が必要です。",
  "macOS 14 Sonoma 或更高版本。分应用音频混音器需要 macOS 14.2 或更高版本。")
k("faq.q3", "Pourquoi des autorisations ?", "Why does it ask for permissions?", "Warum werden Berechtigungen angefragt?", "¿Por qué pide permisos?", "なぜアクセス許可が必要なのですか？", "为什么需要权限？")
k("faq.a3",
  "Seulement pour les modules qui en ont besoin : Calendriers et Rappels, Musique ou Spotify, Caméra pour le miroir, Audio système pour le mixeur. Tout est facultatif.",
  "Only for the modules that need them: Calendars and Reminders, Music or Spotify, Camera for the mirror, System Audio for the mixer. All optional.",
  "Nur für Module, die sie brauchen: Kalender und Erinnerungen, Musik oder Spotify, Kamera für den Spiegel, Systemaudio für den Mixer. Alles optional.",
  "Solo para los módulos que los necesitan: Calendarios y Recordatorios, Música o Spotify, Cámara para el espejo, Audio del sistema para el mezclador. Todo es opcional.",
  "必要なモジュールのみ：カレンダーとリマインダー、ミュージックや Spotify、ミラー用のカメラ、ミキサー用のシステムオーディオ。すべて任意です。",
  "仅用于需要的模块：日历与提醒事项、音乐或 Spotify、镜像所需的摄像头、混音器所需的系统音频。全部可选。")
k("faq.q4", "Y a-t-il des achats intégrés ?", "Are there in-app purchases?", "Gibt es In-App-Käufe?", "¿Hay compras dentro de la app?", "アプリ内課金はありますか？", "有应用内购买吗？")
k("faq.a4",
  "Oui : Notchify Pro et des packs cosmétiques, traités uniquement par Apple. Réglages › Boutique › Restaurer les achats pour les récupérer.",
  "Yes: Notchify Pro and cosmetic packs, handled only by Apple. Settings › Shop › Restore Purchases to get them back.",
  "Ja: Notchify Pro und kosmetische Pakete, ausschließlich über Apple. Einstellungen › Shop › Käufe wiederherstellen.",
  "Sí: Notchify Pro y packs cosméticos, gestionados solo por Apple. Ajustes › Tienda › Restaurar compras para recuperarlos.",
  "はい。Notchify Pro と見た目のパックがあり、決済はすべて Apple が処理します。復元は 設定 › ショップ › 購入を復元 から。",
  "有：Notchify Pro 和外观包，均由 Apple 处理。可在 设置 › 商店 › 恢复购买 中找回。")
k("faq.more", "Une autre question ?", "Another question?", "Noch eine Frage?", "¿Otra pregunta?", "その他のご質問は？", "还有其他问题？")
k("faq.morelink", "Contactez le support", "Contact support", "Support kontaktieren", "Contacta con soporte", "サポートに連絡", "联系支持")

# ---------- FINAL / FOOTER ----------
k("final.title", "Donnez du caractère à votre encoche.", "Give your notch some personality.", "Gib deiner Notch Charakter.", "Dale personalidad a tu notch.", "ノッチに個性を。", "让你的刘海与众不同。")
k("foot.contact", "Contact", "Contact", "Kontakt", "Contacto", "お問い合わせ", "联系")
k("foot.legal",
  "© 2026 Notchify, Benjamin Brossier. Mac, macOS et App Store sont des marques d'Apple Inc.",
  "© 2026 Notchify, Benjamin Brossier. Mac, macOS and App Store are trademarks of Apple Inc.",
  "© 2026 Notchify, Benjamin Brossier. Mac, macOS und App Store sind Marken von Apple Inc.",
  "© 2026 Notchify, Benjamin Brossier. Mac, macOS y App Store son marcas de Apple Inc.",
  "© 2026 Notchify, Benjamin Brossier. Mac、macOS、App Store は Apple Inc. の商標です。",
  "© 2026 Notchify, Benjamin Brossier。Mac、macOS 和 App Store 是 Apple Inc. 的商标。")

# ---------- ALTS ----------
k("alt.icon", "Icône de Notchify", "Notchify icon", "Notchify-Symbol", "Icono de Notchify", "Notchify のアイコン", "Notchify 图标")
k("alt.video", "Démonstration : le notch replié s'ouvre au survol sur le lecteur", "Demo: the collapsed notch opens on hover to show the player", "Demo: Die eingeklappte Notch öffnet sich beim Darüberfahren zum Player", "Demostración: el notch plegado se abre al pasar el ratón y muestra el reproductor", "デモ：閉じたノッチがポインタで開き、プレーヤーを表示", "演示：收起的刘海在悬停时展开为播放器")
k("alt.play", "Notch ouvert sur le lecteur avec pochette et commandes", "Notch open on the player with artwork and controls", "Geöffnete Notch mit Player, Cover und Steuerung", "Notch abierto en el reproductor con carátula y controles", "アートワークと操作ボタンを表示したプレーヤー", "展开的刘海显示播放器、封面和控制按钮")
k("alt.cal", "Notch ouvert sur le calendrier avec événements et rappels", "Notch open on the calendar with events and reminders", "Geöffnete Notch mit Kalender, Terminen und Erinnerungen", "Notch abierto en el calendario con eventos y recordatorios", "予定とリマインダーを表示したカレンダー", "展开的刘海显示日历、日程和提醒事项")
k("alt.shelf", "Étagère du notch avec trois téléchargements en cours", "Notch shelf with three downloads in progress", "Notch-Ablage mit drei laufenden Downloads", "Estante del notch con tres descargas en curso", "3 件のダウンロードを表示したシェルフ", "刘海文件架显示三个正在进行的下载")
k("alt.compTab", "Onglet Compagnon : un chat endormi et ses jauges d'humeur", "Companion tab: a sleeping cat and its mood gauges", "Begleiter-Tab: eine schlafende Katze und ihre Stimmungsanzeigen", "Pestaña Compañero: un gato dormido y sus indicadores de humor", "コンパニオンタブ：眠るネコと気分メーター", "小伙伴标签页：睡着的猫和它的心情指标")
k("alt.compGrid", "Huit compagnons dans le notch", "Eight companions in the notch", "Acht Begleiter in der Notch", "Ocho compañeros en el notch", "ノッチの中の 8 匹のコンパニオン", "刘海里的八个小伙伴")
k("alt.pill", "Notch replié", "Collapsed notch", "Eingeklappte Notch", "Notch plegado", "閉じたノッチ", "收起的刘海")

# ---------- PRIVACY PAGE ----------
k("p.metatitle", "Notchify — Politique de confidentialité", "Notchify — Privacy Policy", "Notchify — Datenschutzerklärung", "Notchify — Política de privacidad", "Notchify — プライバシーポリシー", "Notchify — 隐私政策")
k("p.updated", "Dernière mise à jour : 1er décembre 2026", "Last updated: December 1, 2026", "Zuletzt aktualisiert: 1. Dezember 2026", "Última actualización: 1 de diciembre de 2026", "最終更新日：2026年12月1日", "最后更新：2026 年 12 月 1 日")
k("p.summary",
  "<strong>En résumé :</strong> Notchify fonctionne à 100 % en local sur votre Mac. Aucun compte, aucune donnée personnelle collectée, aucune publicité et aucun outil de suivi ou d'analyse.",
  "<strong>Summary:</strong> Notchify runs 100% locally on your Mac. No accounts, no personal data collected, no ads, and no analytics or tracking tools.",
  "<strong>Kurz gesagt:</strong> Notchify läuft zu 100 % lokal auf deinem Mac. Kein Konto, keine Erhebung personenbezogener Daten, keine Werbung und keine Analyse- oder Tracking-Tools.",
  "<strong>En resumen:</strong> Notchify funciona 100 % en local en tu Mac. Sin cuentas, sin recopilación de datos personales, sin anuncios y sin herramientas de seguimiento ni analíticas.",
  "<strong>概要：</strong>Notchify はすべて Mac 上でローカルに動作します。アカウント不要、個人データの収集なし、広告なし、解析やトラッキングのツールもありません。",
  "<strong>概要：</strong>Notchify 完全在你的 Mac 本地运行。无需账户，不收集个人数据，无广告，也没有任何分析或追踪工具。")
k("p.h1", "1. Données traitées localement", "1. On-device processing", "1. Lokale Verarbeitung", "1. Procesamiento local", "1. デバイス上での処理", "1. 本地处理")
k("p.t1",
  "Les fonctionnalités de Notchify (contrôle de Musique et Spotify, mixeur audio par application, suivi des agents IA locaux, historique du presse-papier avec OCR, calendrier et rappels, moniteur système, étagère AirDrop et miroir caméra) s'exécutent exclusivement sur votre Mac, dans le bac à sable macOS (App Sandbox). Aucune de ces données ne quitte votre appareil.",
  "All core Notchify features (Music and Spotify controls, per-app audio mixer, local AI agent monitoring, clipboard history with OCR, Calendar and Reminders, System Monitor, AirDrop shelf and camera mirror) run strictly on your Mac inside the macOS App Sandbox. None of this data leaves your device.",
  "Alle Funktionen von Notchify (Steuerung von Musik und Spotify, App-Audiomixer, Überwachung lokaler KI-Agenten, Zwischenablage-Verlauf mit OCR, Kalender und Erinnerungen, Systemmonitor, AirDrop-Ablage und Kameraspiegel) laufen ausschließlich auf deinem Mac in der macOS-App-Sandbox. Keine dieser Daten verlässt dein Gerät.",
  "Todas las funciones de Notchify (control de Música y Spotify, mezclador de audio por app, seguimiento de agentes de IA locales, historial del portapapeles con OCR, calendario y recordatorios, monitor del sistema, estante AirDrop y espejo de cámara) se ejecutan exclusivamente en tu Mac, dentro del App Sandbox de macOS. Ninguno de estos datos sale de tu dispositivo.",
  "Notchify の主な機能（ミュージックと Spotify の操作、アプリ別オーディオミキサー、ローカル AI エージェントの監視、OCR 付きクリップボード履歴、カレンダーとリマインダー、システムモニタ、AirDrop シェルフ、カメラミラー）は、すべて macOS の App Sandbox 内で Mac 上でのみ動作します。これらのデータがデバイスの外に出ることはありません。",
  "Notchify 的所有核心功能（音乐与 Spotify 控制、分应用音频混音器、本地 AI 代理监控、带 OCR 的剪贴板历史、日历与提醒事项、系统监视器、隔空投送文件架和摄像头镜像）都只在你的 Mac 上、macOS App Sandbox 内运行。这些数据都不会离开你的设备。")
k("p.h2", "2. Météo locale (position approximative)", "2. Local weather (coarse location)", "2. Lokales Wetter (ungefährer Standort)", "2. Tiempo local (ubicación aproximada)", "2. 現地の天気（おおよその位置）", "2. 本地天气（大致位置）")
k("p.t2",
  "Si vous activez le widget Météo, Notchify détermine une position approximative (arrondie à ~1 km, via les Services de localisation si vous l'autorisez ou par géolocalisation IP via <code>get.geojs.io</code>) pour interroger <code>open-meteo.com</code>. Elle sert uniquement à afficher la météo : elle n'est ni stockée par nous, ni liée à votre identité, ni utilisée à des fins de suivi.",
  "If you enable the Weather widget, Notchify sends an approximate location (rounded to ~1 km, via Location Services if granted or IP geolocation via <code>get.geojs.io</code>) to <code>open-meteo.com</code> solely to fetch your local weather. It is never stored by us, never linked to your identity and never used for tracking.",
  "Wenn du das Wetter-Widget aktivierst, sendet Notchify einen ungefähren Standort (auf ~1 km gerundet, über Ortungsdienste falls erlaubt oder per IP-Geolokalisierung über <code>get.geojs.io</code>) an <code>open-meteo.com</code>, nur um das lokale Wetter abzurufen. Er wird von uns weder gespeichert noch mit deiner Identität verknüpft oder zum Tracking verwendet.",
  "Si activas el widget del Tiempo, Notchify envía una ubicación aproximada (redondeada a ~1 km, mediante los Servicios de localización si los autorizas o por geolocalización IP a través de <code>get.geojs.io</code>) a <code>open-meteo.com</code> solo para obtener el tiempo local. Nunca la almacenamos, ni la vinculamos a tu identidad, ni la usamos para rastrearte.",
  "天気ウィジェットを有効にすると、Notchify はおおよその位置（約 1 km に丸めたもの。許可されていれば位置情報サービス、そうでなければ <code>get.geojs.io</code> による IP ジオロケーション）を <code>open-meteo.com</code> に送信し、現地の天気を取得します。この位置情報を保存したり、個人と結び付けたり、トラッキングに使ったりすることはありません。",
  "如果你启用天气小组件，Notchify 会把大致位置（四舍五入至约 1 公里，经你授权的定位服务，或通过 <code>get.geojs.io</code> 的 IP 定位）发送到 <code>open-meteo.com</code>，仅用于获取本地天气。我们从不存储该位置，也不会将其与你的身份关联或用于追踪。")
k("p.h3", "3. Achats intégrés", "3. In-app purchases", "3. In-App-Käufe", "3. Compras dentro de la app", "3. アプリ内課金", "3. 应用内购买")
k("p.t3",
  "Les achats intégrés (Notchify Pro et packs cosmétiques) sont traités exclusivement par Apple via StoreKit. Nous n'avons accès à aucune information bancaire ni à votre identifiant Apple.",
  "All in-app purchases (Notchify Pro and cosmetic packs) are processed exclusively by Apple via StoreKit. We never see your payment information or Apple Account.",
  "Alle In-App-Käufe (Notchify Pro und kosmetische Pakete) werden ausschließlich von Apple über StoreKit abgewickelt. Wir sehen weder deine Zahlungsdaten noch deinen Apple Account.",
  "Todas las compras dentro de la app (Notchify Pro y packs cosméticos) las procesa exclusivamente Apple mediante StoreKit. Nunca vemos tu información de pago ni tu cuenta de Apple.",
  "アプリ内課金（Notchify Pro と見た目のパック）は、StoreKit を通じて Apple のみが処理します。お支払い情報や Apple アカウントを私たちが目にすることはありません。",
  "所有应用内购买（Notchify Pro 和外观包）均由 Apple 通过 StoreKit 独家处理。我们永远看不到你的付款信息或 Apple 账户。")
k("p.h4", "4. Contact", "4. Contact", "4. Kontakt", "4. Contacto", "4. お問い合わせ", "4. 联系方式")
k("p.t4",
  "Pour toute question relative à la confidentialité, contactez Benjamin Brossier : " + MAIL + ".",
  "For any privacy questions, contact Benjamin Brossier at " + MAIL + ".",
  "Bei Fragen zum Datenschutz kontaktiere Benjamin Brossier: " + MAIL + ".",
  "Para cualquier pregunta sobre privacidad, contacta con Benjamin Brossier: " + MAIL + ".",
  "プライバシーに関するご質問は Benjamin Brossier（" + MAIL + "）までご連絡ください。",
  "如有任何隐私问题，请联系 Benjamin Brossier：" + MAIL + "。")

# ---------- SUPPORT PAGE ----------
k("sp.metatitle", "Notchify — Assistance", "Notchify — Support", "Notchify — Support", "Notchify — Soporte", "Notchify — サポート", "Notchify — 支持")
k("sp.title", "Assistance Notchify", "Notchify Support", "Notchify-Support", "Soporte de Notchify", "Notchify サポート", "Notchify 支持")
k("sp.lead",
  "Besoin d'aide avec Notchify ? Écrivez-nous, nous répondons sous 24 à 48 h.",
  "Need help with Notchify? Reach out anytime, we usually reply within 24–48 hours.",
  "Brauchst du Hilfe mit Notchify? Schreib uns, wir antworten meist innerhalb von 24–48 Stunden.",
  "¿Necesitas ayuda con Notchify? Escríbenos, solemos responder en 24–48 horas.",
  "Notchify でお困りですか？お気軽にご連絡ください。通常 24〜48 時間以内に返信します。",
  "使用 Notchify 遇到问题？欢迎随时联系我们，我们通常在 24–48 小时内回复。")
k("sp.contact", "Contact direct", "Direct contact", "Direkter Kontakt", "Contacto directo", "直接のお問い合わせ", "直接联系")
k("sp.btn", "Envoyer un e-mail", "Email support", "E-Mail senden", "Enviar un correo", "メールを送る", "发送邮件")
k("sp.subject", "Support%20Notchify", "Notchify%20Support", "Notchify%20Support", "Soporte%20Notchify", "Notchify%20Support", "Notchify%20Support")
k("sp.q1", "Configuration requise", "Requirements", "Systemvoraussetzungen", "Requisitos", "動作環境", "系统要求")
k("sp.a1",
  "macOS 14.0 Sonoma ou ultérieur (macOS 14.2+ pour le mixeur audio par application). Fonctionne sur tous les Mac, avec ou sans encoche.",
  "macOS 14.0 Sonoma or later (macOS 14.2+ for the per-app audio mixer). Works on Macs with or without a hardware notch.",
  "macOS 14.0 Sonoma oder neuer (macOS 14.2+ für den App-Audiomixer). Funktioniert auf jedem Mac, mit oder ohne Notch.",
  "macOS 14.0 Sonoma o posterior (macOS 14.2+ para el mezclador de audio por app). Funciona en cualquier Mac, con o sin notch.",
  "macOS 14.0 Sonoma 以降（アプリ別オーディオミキサーは macOS 14.2 以降）。ノッチの有無にかかわらず、すべての Mac で動作します。",
  "macOS 14.0 Sonoma 或更高版本（分应用音频混音器需 macOS 14.2 及以上）。适用于所有 Mac，无论有无刘海。")
k("sp.q2", "Restaurer mes achats", "Restore purchases", "Käufe wiederherstellen", "Restaurar compras", "購入を復元", "恢复购买")
k("sp.a2",
  "Ouvrez Réglages Notchify › Boutique, puis cliquez sur Restaurer les achats.",
  "Open Notchify Settings › Shop and click Restore Purchases.",
  "Öffne Notchify-Einstellungen › Shop und klicke auf Käufe wiederherstellen.",
  "Abre Ajustes de Notchify › Tienda y haz clic en Restaurar compras.",
  "Notchify 設定 › ショップ を開き、「購入を復元」をクリックします。",
  "打开 Notchify 设置 › 商店，然后点击恢复购买。")
k("sp.q3", "Autorisations macOS", "macOS permissions", "macOS-Berechtigungen", "Permisos de macOS", "macOS のアクセス許可", "macOS 权限")
k("sp.a3",
  "Calendrier, Rappels, Caméra (miroir) et Audio système (mixeur) se règlent dans Réglages Système › Confidentialité et sécurité.",
  "Calendar, Reminders, Camera (mirror) and System Audio (mixer) can be granted in System Settings › Privacy & Security.",
  "Kalender, Erinnerungen, Kamera (Spiegel) und Systemaudio (Mixer) lassen sich in Systemeinstellungen › Datenschutz & Sicherheit erlauben.",
  "Calendario, Recordatorios, Cámara (espejo) y Audio del sistema (mezclador) se configuran en Ajustes del Sistema › Privacidad y seguridad.",
  "カレンダー、リマインダー、カメラ（ミラー）、システムオーディオ（ミキサー）は システム設定 › プライバシーとセキュリティ で許可できます。",
  "日历、提醒事项、摄像头（镜像）和系统音频（混音器）可在 系统设置 › 隐私与安全性 中授权。")
k("sp.q4", "Suivi des agents IA", "AI agent monitoring", "Überwachung von KI-Agenten", "Seguimiento de agentes de IA", "AI エージェントの監視", "AI 代理监控")
k("sp.a4",
  "Ouvrez Réglages Notchify › Agents pour autoriser le dossier local de vos agents (Claude Code, Codex, Antigravity) ou activer l'écoute locale.",
  "Open Notchify Settings › Agents to grant access to your local agent folders (Claude Code, Codex, Antigravity) or enable the local listener.",
  "Öffne Notchify-Einstellungen › Agenten, um den Zugriff auf die lokalen Agentenordner (Claude Code, Codex, Antigravity) zu erlauben oder den lokalen Listener zu aktivieren.",
  "Abre Ajustes de Notchify › Agentes para autorizar la carpeta local de tus agentes (Claude Code, Codex, Antigravity) o activar la escucha local.",
  "Notchify 設定 › エージェント を開き、ローカルのエージェントフォルダ（Claude Code、Codex、Antigravity）へのアクセスを許可するか、ローカルリスナーを有効にします。",
  "打开 Notchify 设置 › 代理，授权访问本地代理文件夹（Claude Code、Codex、Antigravity）或启用本地监听。")
