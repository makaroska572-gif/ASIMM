import os
import sys
import subprocess
import threading
import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import imageio_ffmpeg
from doc_engine import convert_document

FFMPEG_PATH = imageio_ffmpeg.get_ffmpeg_exe()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def resource_path(relative_path):
    """Находит путь к ресурсам (иконке) как при запуске из Python, так и внутри .exe"""
    if hasattr(sys, "_MEIPASS"):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

TRANSLATIONS = {
    "RU": {
        "win_title": "ASIMM — Универсальный конвертер",
        "header": "ASIMM Media & Doc Converter",
        "select_files": "Выбрать файлы (можно много)",
        "clear_list": "Очистить список",
        "empty_box": "Список пуст. Выберите картинки, музыку, видео или документы (Word, PDF, TXT)...",
        "cleared_box": "Список очищен. Выберите новые файлы...",
        "select_out": "Папка сохранения...",
        "default_out": "По умолчанию: рядом с файлами (Converted_Output)",
        "custom_out_prefix": "Папка: ",
        "convert_to": "Конвертировать всё в:",
        "select_first": "Сначала выберите файлы",
        "ready": "Готов к работе",
        "start_btn": "Запустить конвертацию",
        "dialog_files": "Выберите один или несколько файлов",
        "filter_all": "Все поддерживаемые (Медиа и Документы)",
        "filter_img": "Изображения",
        "filter_aud": "Аудио и Видео",
        "filter_doc": "Документы (Word, PDF, TXT, MD, HTML)",
        "dialog_dir": "Выберите папку для сохранения готовых файлов",
        "mix_title": "Смешанный выбор",
        "mix_msg": "Вы выбрали разные типы файлов (Картинки: {img}, Аудио: {aud}, Документы: {doc}).\n\nПрограмма оставит самую многочисленную группу: «{chosen}». Продолжить?",
        "warn_title": "Внимание",
        "warn_unsupported": "Выбранные форматы не поддерживаются.",
        "selected_info": "Выбрано файлов: {count} (Режим: {mode})",
        "mode_img": "Изображения",
        "mode_aud": "Аудио / Видео",
        "mode_doc": "Документы",
        "ready_count": "Готово к обработке {count} шт.",
        "processing": "Обработка ({curr} из {tot}): {name}",
        "done_status": "Готово! Успешно: {ok} из {tot}",
        "done_title": "ASIMM — Результат конвертации",
        "done_msg": "Обработка завершена!\nУспешно сконвертировано: {ok} из {tot}\n\nФайлы сохранены в папку:\n{dir}",
        "errors_header": "\n\nОшибки ({count} шт.):\n"
    },
    "EN": {
        "win_title": "ASIMM — Universal Converter",
        "header": "ASIMM Media & Doc Converter",
        "select_files": "Select Files (Multiple)",
        "clear_list": "Clear List",
        "empty_box": "List is empty. Select images, audio, video, or documents (Word, PDF, TXT)...",
        "cleared_box": "List cleared. Select new files...",
        "select_out": "Output Folder...",
        "default_out": "Default: next to source files (Converted_Output)",
        "custom_out_prefix": "Folder: ",
        "convert_to": "Convert all to:",
        "select_first": "Select files first",
        "ready": "Ready to work",
        "start_btn": "Start Conversion",
        "dialog_files": "Select one or more files",
        "filter_all": "All Supported (Media & Docs)",
        "filter_img": "Images",
        "filter_aud": "Audio & Video",
        "filter_doc": "Documents (Word, PDF, TXT, MD, HTML)",
        "dialog_dir": "Select output folder",
        "mix_title": "Mixed Selection",
        "mix_msg": "You selected different file types (Images: {img}, Audio: {aud}, Docs: {doc}).\n\nThe app will keep the largest group: «{chosen}». Continue?",
        "warn_title": "Warning",
        "warn_unsupported": "Selected file formats are not supported.",
        "selected_info": "Selected files: {count} (Mode: {mode})",
        "mode_img": "Images",
        "mode_aud": "Audio / Video",
        "mode_doc": "Documents",
        "ready_count": "Ready to process {count} file(s)",
        "processing": "Processing ({curr} of {tot}): {name}",
        "done_status": "Done! Success: {ok} of {tot}",
        "done_title": "ASIMM — Conversion Result",
        "done_msg": "Processing complete!\nSuccessfully converted: {ok} of {tot}\n\nSaved to folder:\n{dir}",
        "errors_header": "\n\nErrors ({count}):\n"
    },
    "ES": {
        "win_title": "ASIMM — Convertidor Universal",
        "header": "ASIMM Media & Doc Converter",
        "select_files": "Seleccionar archivos (Varios)",
        "clear_list": "Limpiar lista",
        "empty_box": "Lista vacía. Selecciona imágenes, audio, video o documentos (Word, PDF, TXT)...",
        "cleared_box": "Lista limpia. Selecciona nuevos archivos...",
        "select_out": "Carpeta de destino...",
        "default_out": "Por defecto: junto a los archivos (Converted_Output)",
        "custom_out_prefix": "Carpeta: ",
        "convert_to": "Convertir todo a:",
        "select_first": "Primero selecciona archivos",
        "ready": "Listo para trabajar",
        "start_btn": "Iniciar conversión",
        "dialog_files": "Selecciona uno o más archivos",
        "filter_all": "Todos los compatibles (Media y Docs)",
        "filter_img": "Imágenes",
        "filter_aud": "Audio y Video",
        "filter_doc": "Documentos (Word, PDF, TXT, MD, HTML)",
        "dialog_dir": "Selecciona la carpeta de destino",
        "mix_title": "Selección mixta",
        "mix_msg": "Seleccionaste diferentes tipos (Imágenes: {img}, Audio: {aud}, Docs: {doc}).\n\nSe mantendrá el grupo más grande: «{chosen}». ¿Continuar?",
        "warn_title": "Atención",
        "warn_unsupported": "Los formatos seleccionados no son compatibles.",
        "selected_info": "Archivos seleccionados: {count} (Modo: {mode})",
        "mode_img": "Imágenes",
        "mode_aud": "Audio / Video",
        "mode_doc": "Documentos",
        "ready_count": "Listo para procesar {count} archivo(s)",
        "processing": "Procesando ({curr} de {tot}): {name}",
        "done_status": "¡Listo! Éxito: {ok} de {tot}",
        "done_title": "ASIMM — Resultado de conversión",
        "done_msg": "¡Procesamiento completado!\nConvertidos con éxito: {ok} de {tot}\n\nGuardado en la carpeta:\n{dir}",
        "errors_header": "\n\nErrores ({count}):\n"
    }
}

class ASIMMConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.lang = "RU"
        self.geometry("620x610")
        self.resizable(False, False)

        icon_file = resource_path("asimm.ico")
        if os.path.exists(icon_file):
            self.iconbitmap(icon_file)

        self.selected_files = []
        self.custom_output_dir = None
        self.mode = None

        self.image_input_exts = {"png", "jpg", "jpeg", "webp", "bmp", "tiff", "tif", "ico", "gif", "tga", "ppm"}
        self.image_output_formats = ["png", "jpg", "webp", "bmp", "tiff", "ico", "gif", "tga", "pdf"]

        self.audio_input_exts = {
            "mp3", "wav", "ogg", "flac", "m4a", "aac", "wma", "opus", "aiff", "ac3", "amr",
            "mp4", "mkv", "avi", "mov", "webm"
        }
        self.audio_output_formats = ["mp3", "wav", "ogg", "flac", "m4a", "aac", "opus", "wma", "aiff", "ac3"]

        self.doc_input_exts = {"docx", "pdf", "txt", "md", "html", "htm", "csv", "log"}
        self.doc_output_formats = ["docx", "pdf", "txt", "md", "html"]

        self.create_widgets()
        self.apply_language()

    def t(self, key):
        return TRANSLATIONS[self.lang][key]
    def create_widgets(self):
        top_bar = ctk.CTkFrame(self, fg_color="transparent")
        top_bar.pack(fill="x", padx=20, pady=(12, 0))

        self.lang_switch = ctk.CTkSegmentedButton(
            top_bar, values=["RU", "EN", "ES"], command=self.change_language, width=120, height=28
        )
        self.lang_switch.set("RU")
        self.lang_switch.pack(side="right")

        self.title_label = ctk.CTkLabel(self, text="", font=("Roboto", 24, "bold"))
        self.title_label.pack(pady=(5, 10))

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=5)

        self.select_files_btn = ctk.CTkButton(
            btn_frame, text="", command=self.select_files, width=230, height=40, font=("Roboto", 14, "bold")
        )
        self.select_files_btn.pack(side="left", padx=10)

        self.clear_btn = ctk.CTkButton(
            btn_frame,
            text="",
            command=self.clear_list,
            width=140,
            height=40,
            fg_color="#495057",
            hover_color="#343a40",
            font=("Roboto", 13)
        )
        self.clear_btn.pack(side="left", padx=10)

        self.file_textbox = ctk.CTkTextbox(self, width=540, height=150, font=("Roboto", 12))
        self.file_textbox.pack(pady=10)
        self.file_textbox.configure(state="disabled")

        out_frame = ctk.CTkFrame(self, fg_color="transparent")
        out_frame.pack(pady=5)

        self.select_out_btn = ctk.CTkButton(
            out_frame,
            text="",
            command=self.select_output_folder,
            width=170,
            height=35,
            fg_color="#3b5998",
            hover_color="#2d4373",
            font=("Roboto", 13)
        )
        self.select_out_btn.pack(side="left", padx=10)

        self.out_dir_label = ctk.CTkLabel(out_frame, text="", text_color="gray", font=("Roboto", 12))
        self.out_dir_label.pack(side="left", padx=5)

        format_frame = ctk.CTkFrame(self, fg_color="transparent")
        format_frame.pack(pady=10)

        self.format_label = ctk.CTkLabel(format_frame, text="", font=("Roboto", 15))
        self.format_label.pack(side="left", padx=10)

        self.format_menu = ctk.CTkOptionMenu(
            format_frame, values=[""], width=180, height=35, state="disabled"
        )
        self.format_menu.pack(side="left", padx=10)

        self.progress_bar = ctk.CTkProgressBar(self, width=540, height=15)
        self.progress_bar.pack(pady=(10, 5))
        self.progress_bar.set(0)

        self.status_label = ctk.CTkLabel(self, text="", text_color="gray", font=("Roboto", 13))
        self.status_label.pack(pady=5)

        self.convert_btn = ctk.CTkButton(
            self,
            text="",
            command=self.start_batch_thread,
            width=260,
            height=45,
            font=("Roboto", 16, "bold"),
            fg_color="#28a745",
            hover_color="#218838",
            state="disabled"
        )
        self.convert_btn.pack(pady=(10, 20))

    def change_language(self, new_lang):
        self.lang = new_lang
        self.apply_language()

    def apply_language(self):
        self.title(self.t("win_title"))
        self.title_label.configure(text=self.t("header"))
        self.select_files_btn.configure(text=self.t("select_files"))
        self.clear_btn.configure(text=self.t("clear_list"))
        self.select_out_btn.configure(text=self.t("select_out"))
        self.format_label.configure(text=self.t("convert_to"))
        self.convert_btn.configure(text=self.t("start_btn"))

        if self.custom_output_dir:
            display_path = self.custom_output_dir if len(self.custom_output_dir) <= 42 else "..." + self.custom_output_dir[-39:]
            self.out_dir_label.configure(text=f"{self.t('custom_out_prefix')}{display_path}", text_color="#a3c2f7")
        else:
            self.out_dir_label.configure(text=self.t("default_out"), text_color="gray")

        if self.selected_files:
            self.update_ui_after_selection(keep_format=True)
        else:
            self.file_textbox.configure(state="normal")
            self.file_textbox.delete("0.0", "end")
            self.file_textbox.insert("0.0", self.t("empty_box"))
            self.file_textbox.configure(state="disabled")
            self.format_menu.configure(values=[self.t("select_first")])
            self.format_menu.set(self.t("select_first"))
            self.status_label.configure(text=self.t("ready"), text_color="gray")

    def select_output_folder(self):
        folder = filedialog.askdirectory(title=self.t("dialog_dir"))
        if folder:
            self.custom_output_dir = folder
            self.apply_language()

    def select_files(self):
        files = filedialog.askopenfilenames(
            title=self.t("dialog_files"),
            filetypes=[
                (self.t("filter_all"), "*.png *.jpg *.jpeg *.webp *.bmp *.tiff *.tif *.ico *.gif *.tga *.mp3 *.wav *.ogg *.flac *.m4a *.aac *.wma *.opus *.aiff *.ac3 *.mp4 *.mkv *.avi *.mov *.webm *.docx *.pdf *.txt *.md *.html *.htm *.csv"),
                (self.t("filter_doc"), "*.docx *.pdf *.txt *.md *.html *.htm *.csv *.log"),
                (self.t("filter_img"), "*.png *.jpg *.jpeg *.webp *.bmp *.tiff *.tif *.ico *.gif *.tga"),
                (self.t("filter_aud"), "*.mp3 *.wav *.ogg *.flac *.m4a *.aac *.wma *.opus *.aiff *.ac3 *.amr *.mp4 *.mkv *.avi *.mov *.webm")
            ]
        )
        if not files:
            return

        images, audios, docs = [], [], []

        for f in files:
            ext = os.path.splitext(f)[1].lower().replace(".", "")
            if ext in self.image_input_exts:
                images.append(f)
            elif ext in self.audio_input_exts:
                audios.append(f)
            elif ext in self.doc_input_exts:
                docs.append(f)

        groups = [("image", images, self.t("mode_img")), ("audio", audios, self.t("mode_aud")), ("doc", docs, self.t("mode_doc"))]
        non_empty = [g for g in groups if len(g[1]) > 0]

        if not non_empty:
            messagebox.showwarning(self.t("warn_title"), self.t("warn_unsupported"))
            return

        if len(non_empty) > 1:
            largest = max(non_empty, key=lambda x: len(x[1]))
            proceed = messagebox.askyesno(
                self.t("mix_title"),
                self.t("mix_msg").format(img=len(images), aud=len(audios), doc=len(docs), chosen=largest[2])
            )
            if not proceed:
                return
            self.mode, self.selected_files = largest[0], largest[1]
        else:
            self.mode, self.selected_files = non_empty[0][0], non_empty[0][1]

        self.update_ui_after_selection()
    def update_ui_after_selection(self, keep_format=False):
        current_fmt = self.format_menu.get()
        self.file_textbox.configure(state="normal")
        self.file_textbox.delete("0.0", "end")
        
        mode_map = {"image": self.t("mode_img"), "audio": self.t("mode_aud"), "doc": self.t("mode_doc")}
        header_line = self.t("selected_info").format(count=len(self.selected_files), mode=mode_map[self.mode])
        self.file_textbox.insert("end", header_line + "\n" + "-"*50 + "\n")
        
        for idx, f in enumerate(self.selected_files, 1):
            self.file_textbox.insert("end", f"{idx}. {os.path.basename(f)}\n")
        self.file_textbox.configure(state="disabled")

        if self.mode == "image":
            formats = self.image_output_formats
        elif self.mode == "audio":
            formats = self.audio_output_formats
        else:
            formats = self.doc_output_formats

        self.format_menu.configure(values=formats, state="normal")
        if keep_format and current_fmt in formats:
            self.format_menu.set(current_fmt)
        else:
            self.format_menu.set(formats[0])

        self.convert_btn.configure(state="normal")
        self.progress_bar.set(0)
        self.status_label.configure(text=self.t("ready_count").format(count=len(self.selected_files)), text_color="white")

    def clear_list(self):
        self.selected_files = []
        self.mode = None
        self.file_textbox.configure(state="normal")
        self.file_textbox.delete("0.0", "end")
        self.file_textbox.insert("0.0", self.t("cleared_box"))
        self.file_textbox.configure(state="disabled")
        self.format_menu.configure(values=[self.t("select_first")], state="disabled")
        self.format_menu.set(self.t("select_first"))
        self.convert_btn.configure(state="disabled")
        self.progress_bar.set(0)
        self.status_label.configure(text=self.t("ready"), text_color="gray")

    def start_batch_thread(self):
        self.convert_btn.configure(state="disabled")
        self.select_files_btn.configure(state="disabled")
        self.clear_btn.configure(state="disabled")
        self.select_out_btn.configure(state="disabled")
        self.lang_switch.configure(state="disabled")
        threading.Thread(target=self.process_batch, daemon=True).start()

    def process_batch(self):
        target_format = self.format_menu.get()
        total = len(self.selected_files)
        success_count = 0
        errors = []

        if self.custom_output_dir:
            output_dir = self.custom_output_dir
        else:
            base_dir = os.path.dirname(self.selected_files[0])
            output_dir = os.path.join(base_dir, "Converted_Output")
            
        os.makedirs(output_dir, exist_ok=True)

        startupinfo = None
        if os.name == "nt":
            startupinfo = subprocess.STARTUPINFO()
            startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW

        for index, file_path in enumerate(self.selected_files, 1):
            filename = os.path.basename(file_path)
            name_without_ext = os.path.splitext(filename)[0]
            output_path = os.path.join(output_dir, f"{name_without_ext}.{target_format}")

            if os.path.abspath(file_path) == os.path.abspath(output_path):
                output_path = os.path.join(output_dir, f"{name_without_ext}_new.{target_format}")

            self.after(0, self.update_progress, index, total, filename)

            try:
                if self.mode == "image":
                    img = Image.open(file_path)
                    if target_format in ["jpg", "jpeg", "bmp", "pdf"] and img.mode in ("RGBA", "P", "LA"):
                        img = img.convert("RGB")
                    if target_format == "ico":
                        img.thumbnail((256, 256))
                    img.save(output_path)

                elif self.mode == "audio":
                    command = [FFMPEG_PATH, "-y", "-i", file_path, "-vn", output_path]
                    subprocess.run(
                        command,
                        check=True,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                        startupinfo=startupinfo
                    )

                elif self.mode == "doc":
                    convert_document(file_path, output_path, target_format)

                success_count += 1
            except Exception as e:
                errors.append(f"{filename}: {str(e)}")

        self.after(0, self.on_batch_complete, success_count, total, output_dir, errors)

    def update_progress(self, current, total, filename):
        progress = current / total
        self.progress_bar.set(progress)
        self.status_label.configure(
            text=self.t("processing").format(curr=current, tot=total, name=filename),
            text_color="#ffc107"
        )

    def on_batch_complete(self, success_count, total, output_dir, errors):
        self.convert_btn.configure(state="normal")
        self.select_files_btn.configure(state="normal")
        self.clear_btn.configure(state="normal")
        self.select_out_btn.configure(state="normal")
        self.lang_switch.configure(state="normal")
        self.status_label.configure(
            text=self.t("done_status").format(ok=success_count, tot=total),
            text_color="#28a745"
        )

        msg = self.t("done_msg").format(ok=success_count, tot=total, dir=output_dir)
        if errors:
            msg += self.t("errors_header").format(count=len(errors)) + "\n".join(errors[:5])

        messagebox.showinfo(self.t("done_title"), msg)
        if os.name == "nt" and success_count > 0:
            os.startfile(output_dir)

if __name__ == "__main__":
    app = ASIMMConverterApp()
    app.mainloop()
