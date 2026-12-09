<img width="614" height="639" alt="image" src="https://github.com/user-attachments/assets/c2309cdb-b363-4474-ab88-c3de41d98b70" />
# ASIMM

Надоело зависеть от кривых онлайн-конвертеров с рекламой, лимитами на вес файла и ожиданием в очереди. Поэтому написал на Python свой офлайн-комбайн с нормальным темным интерфейсом. 

Всё работает локально на твоем компе без интернета. Закинул пачку файлов -> выбрал формат -> получил результат.

### Что умеет:
* **Пакетная обработка:** можно выделить сразу хоть 50 фоток, треков или документов, а не тыкать по одному.
* **Картинки:** `PNG`, `JPG`, `WEBP`, `BMP`, `TIFF`, `ICO` (сам подгоняет размер под иконки Windows), `GIF`, `TGA` и сборка в `PDF`.
* **Музыка и вырезка звука из видео:** `MP3`, `WAV`, `OGG`, `FLAC`, `M4A`, `AAC`, `WMA`, `OPUS`, `AIFF`, `AC3`. Можно закинуть видос (`MP4`, `MKV`, `AVI`, `MOV`, `WEBM`) и вытащить из него чистый звук.
* **Документы (без установленного Word):** переводит `DOCX`, `PDF`, `TXT`, `MD` и `HTML` друг в друга. Кириллица в PDF не ломается.
* **Выбор папки:** можно указать куда сохранять готовые файлы, либо прога сама сложит их в папку `Converted_Output` рядом с исходниками.
* **Языки:** в правом верхнем углу переключается между **RU**, **EN** и **ES**.

---

### Как запустить (для обычных пользователей Windows)
1. Заходишь справа в раздел **[Releases](https://github.com)** и качаешь **`ASIMM.exe`**.
2. Запускаешь двойным кликом. Устанавливать Python или какие-то кодеки не нужно — всё уже зашито внутрь.

*(Windows SmartScreen может ругнуться при первом запуске, потому что у проги нет платной подписи Microsoft. Жмешь «Подробнее» -> «Выполнить в любом случае»).*

---

### Запуск из исходников (если хочешь поменять код под себя)
1. Ставишь библиотеки:
   ```bash
   pip install customtkinter Pillow imageio-ffmpeg python-docx pypdf fpdf2 markdown
   ```
2. Генерируешь иконку и запускаешь:
   ```bash
   python make_icon.py
   python converter.py
   ```

---
---

# ASIMM (English)

Got tired of bloated online converters with ads, file size limits, and queues. So I wrote my own lightweight offline batch converter in Python with a clean dark UI.

Everything runs locally on your PC. Drop a bunch of files -> pick a format -> done.

### Features:
* **Batch processing:** convert dozens of images, tracks, or docs at once.
* **Images:** `PNG`, `JPG`, `WEBP`, `BMP`, `TIFF`, `ICO` (auto-resized for Windows), `GIF`, `TGA`, `PDF`.
* **Audio & Video-to-Audio:** `MP3`, `WAV`, `OGG`, `FLAC`, `M4A`, `AAC`, `WMA`, `OPUS`, `AIFF`, `AC3`. Drop a video (`MP4`, `MKV`, `AVI`, `MOV`, `WEBM`) to extract its audio track.
* **Documents (no MS Word needed):** converts `DOCX`, `PDF`, `TXT`, `MD`, and `HTML` back and forth.
* **Custom output folder:** save files wherever you want, or let it create a `Converted_Output` folder automatically.
* **Languages:** instant switch between **RU**, **EN**, and **ES** in the top-right corner.

### Quick Start (Windows)
Download **`ASIMM.exe`** from **[Releases](https://github.com)** and double-click to run. No Python or extra codecs required.
