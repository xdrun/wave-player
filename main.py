import sys
from PySide6.QtWidgets import QWidget, QFrame, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider, QLineEdit, QStackedWidget, QMenu, QScrollArea, QFileDialog, QFormLayout, QSizePolicy, QDialog, QMessageBox, QCheckBox
from PySide6.QtCore import Qt, QUrl, QPoint, QSize
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtGui import QPixmap, QIcon


class HomePage(QWidget):

    def __init__(self):
        super().__init__()
        self.resize(1200, 720)
        self.setWindowTitle("Sound Player")
        self.setStyleSheet("background-color: #121212;")
        self.layoutV = QVBoxLayout()
        self.layoutH = QHBoxLayout()

        self.main_cont()
        self.side_bar()
        self.main_music()
        self.help_button()
        self.main_label()
        self.photo_music()
        self.progress_slider()
        self.music_button()
        self.like_button()
        self.setup_repeat_button()
        self.tracks()
        self.volume_slider()
        self.widgetstack()
        self.home_button()
        self.search_bar()
        self.dowload_button()
        self.home_layout()
        self.recently_track(self.track)
        self.liked_track_list()
        self.history_track()
        self.init_playlists()
        self.liked_track()
        self.recently_playlist()
        self.render_playlists()
        self.liked_playlist()
        self.apply_track()
        self.sync_library()

        self._style_nav_button(self.h_but, "home")
        self._style_nav_button(self.library_but, "library")
        self._style_nav_button(self.dowload_but, "download")

        self.set_active_nav("home")

        self.card_layout.addStretch()

    def home_button(self):
        self.left_button = QVBoxLayout()
        self.left_button.setContentsMargins(80, 24, 24, 0)
        self.left_button.setSpacing(12)

        self.nav_row = QHBoxLayout()
        self.nav_row.setSpacing(10)

        self.h_but = QPushButton("Главная")
        self.h_but.setFixedSize(90,30)
        self.h_but.setStyleSheet("color: white; font-weight: bold; font-size: 18px; border-radius: 8px;")

        self.library_but = QPushButton("Библиотека")
        self.library_but.setFixedSize(120,30)
        self.library_but.setStyleSheet("color: white; font-weight: bold; font-size: 18px; border-radius: 8px;")

        self.nav_row.addWidget(self.h_but)
        self.nav_row.addWidget(self.library_but)

        self.left_button.addLayout(self.nav_row)
        self.left_button.addWidget(self.stack)

        self.layoutH.addLayout(self.left_button)
        self.layoutH.addStretch()
        self.layoutH.addWidget(self.widget)

        self.h_but.clicked.connect(self.onhome)
        self.library_but.clicked.connect(self.onlibrary)
    
    def search_bar(self):
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск..")
        self.search_input.setFixedSize(360, 34)
        self.search_input.setStyleSheet("background-color: #202020; color: white; border-radius: 4px; padding: 0 10px; font-size: 14px")

        self.nav_row.addWidget(self.search_input)
        self.nav_row.addStretch()

        self.search_input.textChanged.connect(self.apply_search)

    def apply_search(self, text=""):
        query = text.strip().lower()

        def track_matches(track):
            if not query:
                return True
            return query in track["title"].lower() or query in track["author"].lower()

        def playlist_matches(playlist):
            if not query:
                return True
            return query in playlist["title"].lower()

        self._render_track_list(self.recent_track_layout, [t for t in self.recent_track if track_matches(t)])
        self._render_track_list(self.liked_track_layout, [t for t in self.liked_tracks if track_matches(t)], add_stretch=True)

        while self.recently_playlist_layout.count():
            item = self.recently_playlist_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
        for playlist in self.playlists:
            if playlist_matches(playlist):
                self.recently_playlist_layout.addWidget(self.playlist_card(playlist))
        self.recently_playlist_layout.addStretch()

        self.library_page.clear_section("recent")
        for track in self.recent_track:
            if track_matches(track):
                self.library_page.add_card("recent", self.recently_card(track))

        self.library_page.clear_section("liked")
        for track in self.liked_tracks:
            if track_matches(track):
                self.library_page.add_card("liked", self.recently_card(track))

        self.library_page.clear_section("history")
        for track in self.history_items:
            if track_matches(track):
                self.library_page.add_card("history", self.recently_card(track))

        self.library_page.clear_section("playlists")
        for playlist in self.playlists:
            if playlist_matches(playlist):
                self.library_page.add_card("playlists", self.playlist_card(playlist))

    def _render_track_list(self, layout, tracks, add_stretch=False):
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for track in tracks:
            layout.addWidget(self.recently_card(track))

        if add_stretch:
            layout.addStretch()

    def dowload_button(self):
        self.dowload_page = DowloadPage()
        self.stack.addWidget(self.dowload_page)

        self.dowload_but = QPushButton("Загрузить")
        self.dowload_but.setFixedSize(100, 30)
        self.dowload_but.setStyleSheet("color: white; font-weight: bold; font-size: 18px; border-radius: 8px;")

        insert_index = max(0, self.nav_row.count() - 1)
        self.nav_row.insertWidget(insert_index, self.dowload_but)

        self.dowload_but.clicked.connect(self.ondowload)

    def ondowload(self):
        self.stack.setCurrentWidget(self.dowload_page)
        self.set_active_nav("dowload")

    def widgetstack(self):
        self.stack = QStackedWidget()
        self.home_page = QWidget()
        self.library_page = LibraryPage()

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.library_page)
        self.stack.setCurrentWidget(self.home_page)

    def apply_track(self):
        if not self.active_queue:
            return
        self.track_index = self.track_index % len(self.active_queue)
        self.current_track = self.active_queue[self.track_index]
        self.title_label.setText(self.current_track["title"])
        self.author_label.setText(self.current_track["author"])
        pixmap = QPixmap(self.current_track["cover"])
        scaled = pixmap.scaled(360, 360, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover_label.setPixmap(scaled)
        self.music.setSource(QUrl.fromLocalFile(self.current_track["audio"]))

        self.move_recently(self.current_track)
        self.update_like_button()

    NAV_BTN_QSS = """
        QPushButton {
            background-color: transparent;
            color: #9e9e9e;
            font-weight: bold;
            font-size: 18px;
            border: none;
            border-radius: 8px;
            padding: 4px 8px;
        }
        QPushButton:hover {
            color: #dcdcdc;
            background-color: transparent;
        }
        QPushButton[active="true"] {
            color: white;
        }
        QPushButton[active="true"]:hover {
            color: white;
            background-color: transparent;
        }
        """


    def _style_nav_button(self, btn, key):
        btn.setProperty("active", "false")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet(self.NAV_BTN_QSS)
        btn.setProperty("nav_key", key)


    def set_active_nav(self, active_key):
        nav_buttons = {
            "home": getattr(self, "h_but", None),
            "library": getattr(self, "library_but", None),
            "dowload": getattr(self, "dowload_but", None),
        }

        for key, btn in nav_buttons.items():
            if btn is None:
                continue
            is_active = "true" if key == active_key else "false"
            btn.setProperty("active", is_active)

            btn.style().unpolish(btn)
            btn.style().polish(btn)
            btn.update()

    def onhome(self):
        self.stack.setCurrentWidget(self.home_page)
        self.set_active_nav("home")

    def onlibrary(self):
        self.stack.setCurrentWidget(self.library_page)
        self.set_active_nav("library")

    def tracks(self):
        self.track_index = 0
        self.track = [
            {
          "title": "Ты похож на кота",
          "audio": "assets/kot.mp3",
          "cover": "assets/kot.jpg",
          "author": "ШГШ"
             },
             {
          "title": "С888ОН",
          "audio": "assets/nakolki.mp3",
          "cover": "assets/nakolki.jpg",
          "author": "Onda Andar"
             },
             {
          "title": "Ван Хельсинг",
          "audio": "assets/vanhelsing.mp3",
          "cover": "assets/vanhelsing.jpg",
          "author": "Королевский17"
              },
              {
          "title": "Причина это ты",
          "audio": "assets/it is you.mp3",
          "cover": "assets/it is you.jpg",
          "author": "zhanulka"
              },
              {
          "title": "Голая",
          "audio": "assets/golaya.mp3",
          "cover": "assets/golaya.jpg",
          "author": "zhanulka"
              },
                     ]

    def main_cont(self):
        self.widget = QWidget()
        self.card_layout = QVBoxLayout()
        self.setLayout(self.layoutH)
        self.widget.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.widget.setStyleSheet("background-color: #202020;")
        self.layoutH.addWidget(self.widget)
        self.widget.setFixedWidth(460)
        self.layoutH.setContentsMargins(0, 0, 0, 0)
        self.layoutH.setSpacing(0)
        
        self.card_layout.addStretch()
        self.card_layout.setSpacing(14)
        self.card_layout.setContentsMargins(24, 24, 24, 24)

        self.widget.setLayout(self.card_layout)

    def side_bar(self):
        self.sidebar = QWidget()
        self.sidebar.setFixedWidth(300)
        self.sidebar.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.sidebar.setStyleSheet("background-color: #121212;")
        self.layoutH.addWidget(self.sidebar)

        self.slide_layout = QVBoxLayout(self.sidebar)
        
        history_label = QLabel("История прослушиваний")
        history_label.setContentsMargins(0, 48, 0, 0)
        history_label.setStyleSheet("color: white; font-size: 20px; font-weight: bold;")
        self.slide_layout.addWidget(history_label)

        self.history_list_layout = QVBoxLayout()
        self.history_list_layout.setContentsMargins(24, 0, 0, 0)

        history_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.slide_layout.addLayout(self.history_list_layout)

        self.slide_layout.addStretch()     

    def help_button(self):
        top_bar = QHBoxLayout()
        top_bar.setContentsMargins(12, 10, 12, 0)

        self.help_but = QPushButton("•••")
        self.help_but.setFixedSize(28, 24)
        self.help_but.setCursor(Qt.CursorShape.PointingHandCursor)
        self.help_but.setStyleSheet(""" 
        QPushButton {
        color: white; font-size: 16px; border: none; border-radius: 4px;
        }
        QPushButton:hover {
        color: white; background-color: #202020;
        }""")

        top_bar.addWidget(self.help_but)
        top_bar.addStretch()

        self.slide_layout.insertLayout(0, top_bar)

        self.help_menu = QMenu(self)
        self.help_menu.setCursor(Qt.CursorShape.PointingHandCursor)
        self.help_menu.setStyleSheet("""
        QMenu {
            background-color: transparent;
            color: white;
            border: 1px solid #2a2a2a;
            border-radius: 6px;
            padding: 4px;
        }
        QMenu::item {
            padding: 6px 14px;
            border-radius: 4px;
        }
        QMenu::item:selected {
            background-color: #282828;
            color: white;
        }
        QMenu::separator {
            height: 1px;
            background: #2a2a2a;
            margin: 4px 8px;
        }
        """)

        setting_action = self.help_menu.addAction("Настройки")
        language_action = self.help_menu.addAction("Язык")
        clear_history_action = self.help_menu.addAction("Очистить историю")
        self.help_menu.addSeparator()
        about_action = self.help_menu.addAction("О програме")

        setting_action.triggered.connect(self.open_setting)
        language_action.triggered.connect(self.change_language)
        clear_history_action.triggered.connect(self.clear_history)
        about_action.triggered.connect(self.open_about)

        self.help_but.clicked.connect(self.open_help_menu)

    DIALOG_QSS = """
        QDialog {
            background-color: ;
            color: white;
            font-size: 14px;
        }
        QLabel {
            color: #e0e0e0;
        }
        QCheckBox {
            color: white;
            spacing: 8px;
        }
        QCheckBox::indicator {
            width: 18px;
            height: 18px;
            border-radius: 4px;
            border: 1px solid #555555;
            background-color: transparent;
        }
        QCheckBox::indicator:checked {
            background-color: white;
            border-color: white;
        }
        QComboBox {
            background-color: #202020;
            color: white;
            border: 1px solid #333333;
            border-radius: 6px;
            padding: 6px 10px;
        }
        QComboBox QAbstractItemView {
            background-color: #181818;
            color: white;
            selection-background-color: #282828;
        }
        QPushButton {
            background-color: #282828;
            color: white;
            border: none;
            border-radius: 6px;
            padding: 8px 14px;
            font-weight: bold;
        }
        QPushButton:hover {
            background-color: #363636;
        }
        """

    def open_help_menu(self):
        self.help_menu.exec(self.help_but.mapToGlobal(self.help_but.rect().bottomLeft()))

    def open_setting(self):
        dlg = QDialog(self)
        dlg.setWindowTitle("Настройки")
        dlg.resize(420, 220)
        dlg.setMinimumSize(360, 180)
        dlg.setStyleSheet(self.DIALOG_QSS)

        layout = QVBoxLayout(dlg)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        auto_repeat_cb = QCheckBox("Автоповтор текущего трека")
        auto_repeat_cb.setChecked(getattr(self, "is_repeat", False))
        layout.addWidget(auto_repeat_cb)

        layout.addStretch()

        save_btn = QPushButton("Сохранить")
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(dlg.accept)
        layout.addWidget(save_btn)

        if dlg.exec() == QDialog.DialogCode.Accepted:
            self.is_repeat = auto_repeat_cb.isChecked()
            if hasattr(self, "apply_repeat_style"):
                self.apply_repeat_style()
            if hasattr(self, "save_data"):
                self.save_data()

    def change_language(self):
        current = getattr(self, "lang", "ru")
        self.lang = "en" if current == "ru" else "ru"

        if hasattr(self, "apply_language"):
            self.apply_language()
        if hasattr(self, "save_data"):
            self.save_data()

        lang_name = "English" if self.lang == "en" else "Русский"
        msg = QMessageBox(self)
        msg.setWindowTitle("Язык" if self.lang == "ru" else "Language")
        msg.setText(
            f"Выбран язык: {lang_name}"
            if self.lang == "ru"
            else f"Selected language: {lang_name}"
        )
        msg.setMinimumSize(360, 160)
        msg.setStyleSheet(self.DIALOG_QSS)
        msg.exec()

    def clear_history(self):
        dlg = QDialog()
        dlg.setWindowTitle("Очистить историю")
        dlg.setMinimumSize(360, 160)
        dlg.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        dlg.setStyleSheet(self.DIALOG_QSS)

        layout = QVBoxLayout(dlg)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(16)

        label = QLabel("Очистить историю прослушиваний?")
        layout.addWidget(label)

        layout.addStretch()

        btns = QHBoxLayout()
        btns.setSpacing(10)

        no_btn = QPushButton("Нет")
        yes_btn = QPushButton("Да")
        no_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        yes_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        no_btn.clicked.connect(dlg.reject)
        yes_btn.clicked.connect(dlg.accept)

        btns.addStretch()
        btns.addWidget(no_btn)
        btns.addWidget(yes_btn)
        layout.addLayout(btns)

        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        if hasattr(self, "history_items"):
            self.history_items.clear()

        if hasattr(self, "render_history"):
            self.render_history()

        if hasattr(self, "sync_library"):
            self.sync_library()

        if hasattr(self, "save_data"):
            self.save_data()

    def open_about(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("О программе")
        msg.setText("<b>Sound Player</b><br>Минималистичный плеер на PySide6")
        msg.setMinimumSize(360, 160)
        msg.setStyleSheet(self.DIALOG_QSS)
        msg.exec()

    def history_track(self):
        self.history_items = []

    def add_history(self, track):
        self.history_items = [
            item for item in self.history_items
            if not (item["title"] == track["title"] and item["author"] == track["author"])
        ]
        self.history_items.insert(0, track)
        self.render_history()

        self.sync_library()
        
    def render_history(self):
        while self.history_list_layout.count():
            item = self.history_list_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for track in self.history_items:
            row = QHBoxLayout()

            cover = QLabel()
            pixmap = QPixmap(track["cover"])
            cover.setPixmap(pixmap.scaled(48, 48, Qt.AspectRatioMode.KeepAspectRatio))

            text_box = QVBoxLayout()
            text_box.setSpacing(2)
            
            title = QLabel(track["title"])
            title.setStyleSheet("color: white; font-size: 18px;")

            author = QLabel(track["author"])
            author.setStyleSheet("color: grey; font-size: 16px;")

            text_box.addWidget(title)
            text_box.addWidget(author)

            row.addWidget(cover)
            row.addLayout(text_box)
            row.addStretch()

            wrapper = QWidget()
            wrapper.setLayout(row)
            self.history_list_layout.addWidget(wrapper)


    def main_label(self):
        self.title_label = QLabel()
        self.title_label.resize(420, 220)
        self.title_label.setStyleSheet("font-size: 18px; font-weight: bold; color: white;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.author_label = QLabel()
        self.author_label.resize(420, 220)
        self.author_label.setStyleSheet("font-size: 16px; font-weight: bold; color: grey;")
        self.author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.card_layout.addWidget(self.title_label)
        self.card_layout.addWidget(self.author_label)

    def main_music(self):
        self.music = QMediaPlayer()
        self.audio_output = QAudioOutput()

        self.music.setSource(QUrl.fromLocalFile("assets/nakolki.mp3"))
        self.audio_output.setVolume(0.5)
        self.music.setAudioOutput(self.audio_output)
        self.music.playbackState()

    def music_button(self):
        self.buttons = QHBoxLayout()
        self.buttons.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.back_but = QPushButton("⏮")
        self.back_but.setFixedSize(38, 38)
        self.back_but.setStyleSheet(""" 
        QPushButton {
            background-color: transparent;
            color: white;
            border: none;
            border-radius: 16px;
        }
        QPushButton:hover {
            color: rgba(255, 255, 255, 0.12);
        }
        QPushButton: pressed {
            color: rgba(255, 255, 255, 0.2);
        }
        """)

        self.next_but = QPushButton("⏭")
        self.next_but.setFixedSize(38, 38)
        self.next_but.setStyleSheet("""
        QPushButton {
            background-color: transparent;
            color: white;
            border: none;
            border-radius: 16px;
        }
        QPushButton:hover {
            color: rgba(255, 255, 255, 0.12);
        }
        QPushButton: pressed {
            color: rgba(255, 255, 255, 0.2);
        }
        """)

        self.mus_but = QPushButton("▶")
        self.mus_but.setFixedSize(48,48)
        self.mus_but.setStyleSheet("""
        QPushButton {
            background-color: transparent;
            color: white;
            border: none;
            border-radius: 16px;
        }
        QPushButton:hover {
            color: rgba(255, 255, 255, 0.12);
        }
        QPushButton: pressed {
            color: rgba(255, 255, 255, 0.2);
        }
        """)

        self.buttons.addWidget(self.back_but)
        self.buttons.addWidget(self.mus_but)
        self.buttons.addWidget(self.next_but)

        self.card_layout.addLayout(self.buttons)

        self.back_but.clicked.connect(self.back_button)
        self.mus_but.clicked.connect(self.toggle_play)
        self.next_but.clicked.connect(self.next_button)

    def toggle_play(self):
        if self.music.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.music.pause()
            self.mus_but.setText("▶")
        else:
            self.music.play()
            self.mus_but.setText("⏸")

        self.add_history(self.current_track)

    def back_button(self):
        self.track_index = (self.track_index - 1) % len(self.active_queue)
        self.apply_track()


    def next_button(self):
        self.track_index = (self.track_index + 1) % len(self.active_queue)
        self.apply_track()


    def volume_change(self, value):
        self.audio_output.setVolume(value / 100)
        self.vol_label.setText(f"{value}%")

    def volume_slider(self):
        spacer = QLabel("")
        spacer.setFixedWidth(38)

        self.vol_layout = QHBoxLayout()
        self.vol_layout.setContentsMargins(0, 0, 0, 0)
        self.vol_layout.setSpacing(8)

        self.v_slider = QSlider(Qt.Orientation.Horizontal)
        self.v_slider.setRange(0, 100)
        self.v_slider.setValue(50)
        self.v_slider.setFixedHeight(20)
        self.v_slider.setStyleSheet("""
        QSlider::groove:horizontal {
            height: 4px;
            background: #535353;
            border-radius: 2px;
        }
        QSlider::sub-page:horizontal {
            background: white;
            border-radius: 2px;
        }
        QSlider::handle:horizontal {
            background: white;
            width: 12px;
            height: 12px;
            margin: -4px 0;
            border-radius: 6px;
        }
        QSlider::handle:horizontal:hover {
            width: 14px;
            height: 14px;
            margin: -5px 0;
            border-radius: 7px;
        }
        """)

        def on_vol_click(event):
            if event.button() == Qt.MouseButton.LeftButton and self.v_slider.maximum() > self.v_slider.minimum():
                ratio = max(0.0, min(1.0, event.position().x() / max(1, self.v_slider.width())))
                span = self.v_slider.maximum() - self.v_slider.minimum()
                value = int(self.v_slider.minimum() + ratio * span)
                self.v_slider.setValue(value)
            QSlider.mousePressEvent(self.v_slider, event)

        self.v_slider.mousePressEvent = on_vol_click
        self.v_slider.valueChanged.connect(self.volume_change)

        self.vol_label = QLabel("50%")
        self.vol_label.setFixedWidth(42)
        self.vol_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.vol_label.setStyleSheet("color: white;")

        self.vol_layout.addWidget(spacer)        
        self.vol_layout.addWidget(self.v_slider, stretch=1)
        self.vol_layout.addWidget(self.vol_label)
        self.card_layout.addLayout(self.vol_layout)

    def photo_music(self):
        self.ph_mus = QPixmap("assets/nakolki.jpg")
        self.cover_label = QLabel()
        self.scaled_pixmap = self.ph_mus.scaled(
            360, 360,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        self.cover_label.setPixmap(self.scaled_pixmap)
        self.card_layout.addWidget(self.cover_label, alignment=Qt.AlignmentFlag.AlignCenter)
   
    def update_duration(self, duration):
        self.slider.setRange(0, duration)
        self.time_total.setText(self.format_time(duration))
        
    def update_position(self, position):
        self.slider.setValue(position)
        self.time_current.setText(self.format_time(position))

    def seek_position(self, position):
        self.music.setPosition(position)
        self.time_current.setText(self.format_time(position))

    def progress_slider(self):
        row_layout = QHBoxLayout()
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(10)

        self.time_current = QLabel("00:00")
        self.time_current.setStyleSheet("color: white; font-size: 12px;")

        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setMinimumWidth(180)
        self.slider.setStyleSheet("""
        QSlider::groove:horizontal {
            height: 4px;
            background: #535353;
            border-radius: 2px;
        }
        QSlider::sub-page:horizontal {
            background: white;
            border-radius: 2px;
        }
        QSlider::handle:horizontal {
            background: white;
            width: 12px;
            height: 12px;
            margin: -4px 0;
            border-radius: 6px;
        }
        QSlider::handle:horizontal:hover {
            width: 14px;
            height: 14px;
            margin: -5px 0;
            border-radius: 7px;
        }
        """)

        def on_slider_click(event):
            if event.button() == Qt.MouseButton.LeftButton and self.slider.maximum() > self.slider.minimum():
                ratio = max(0.0, min(1.0, event.position().x() / max(1, self.slider.width())))
                span = self.slider.maximum() - self.slider.minimum()
                value = int(self.slider.minimum() + ratio * span)
                self.slider.setValue(value)
                self.seek_position(value)
            QSlider.mousePressEvent(self.slider, event)

        self.slider.mousePressEvent = on_slider_click

        self.time_total = QLabel("00:00")
        self.time_total.setStyleSheet("color: white; font-size: 12px;")

        row_layout.addWidget(self.time_current)
        row_layout.addWidget(self.slider)
        row_layout.addWidget(self.time_total)

        self.card_layout.addLayout(row_layout)
        
        if hasattr(self, "music"):
            self.music.durationChanged.connect(self.update_duration)
            self.music.positionChanged.connect(self.update_position)
        self.slider.sliderMoved.connect(self.seek_position)
    
    def format_time(self, ms: int) -> str:
        if ms < 0:
            ms = 0
        total_sec = ms // 1000
        minutes = total_sec // 60
        seconds = total_sec % 60
        return f"{minutes:02d}:{seconds:02d}"

    def setup_repeat_button(self, target_layout=None):
        layout = target_layout or getattr(self, "buttons", None)
        if layout is None:
            return

        self.is_repeat = False

        self.repeat_btn = QPushButton("⟳")
        self.repeat_btn.setFixedSize(36, 36)
        self.repeat_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.apply_repeat_style()

        def toggle_repeat():
            self.is_repeat = not self.is_repeat
            self.apply_repeat_style()

        self.repeat_btn.clicked.connect(toggle_repeat)
        if hasattr(self, "music"):
            self.music.mediaStatusChanged.connect(self.on_media_status_changed)

        layout.insertWidget(0, self.repeat_btn)
        self.repeat_btn.show()

    def apply_repeat_style(self):
        if getattr(self, "is_repeat", False):
            self.repeat_btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #1db954;
                    font-size: 16px;
                    border: none;
                    border-radius: 18px;
                }
                QPushButton:hover {
                    background-color: transparent;
                    color: #1ed760;
                }
            """)
        else:
            self.repeat_btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent;
                    color: #b3b3b3;
                    font-size: 16px;
                    border: none;
                    border-radius: 18px;
                }
                QPushButton:hover {
                    background-color: transparent;
                    color: white;
                }
            """)

    def on_media_status_changed(self, status):
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            if getattr(self, "is_repeat", False):
                self.music.setPosition(0)
                self.music.play()
            elif hasattr(self, "next_button"):
                self.next_button()

    def home_layout(self):
        self.basic_layout = QVBoxLayout(self.home_page)

    def recently_card(self, track):
        frame = QFrame(self.home_page)
        card_layout = QVBoxLayout()

        label_cover = QLabel()
        pixmap = QPixmap(track["cover"])
        scaled = pixmap.scaled(160, 160, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        label_cover.setPixmap(scaled)

        label_author = QLabel(track["author"])
        label_author.setStyleSheet("color: white; font-size: 14px;")

        label_name = QLabel(track["title"])
        label_name.setStyleSheet("color: grey; font-size: 14px;")

        card_layout.addWidget(label_cover)
        card_layout.addWidget(label_author)
        card_layout.addWidget(label_name)

        frame.setLayout(card_layout)
        return frame

    def recently_track(self, tracks):
        self.basic_layout.setContentsMargins(0, 52, 0, 0)

        label = QLabel("Недавно игравшие")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        scroll, self.recent_track_layout = self._create_home_scroll_row()
        self.basic_layout.addWidget(scroll)
        self.basic_layout.addSpacing(52)

        self.recent_track = list(self.track)
        self.render_recent_track()

    def render_recent_track(self):
        layout = self.recent_track_layout
        while layout.count() > 1:
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for track in self.recent_track:
            layout.insertWidget(layout.count() - 1, self.recently_card(track))
    
    def move_recently(self, track):
        if track in self.recent_track:
            self.recent_track.remove(track)
        self.recent_track.insert(0, track)
        self.render_recent_track()

        self.sync_library()

    def liked_track(self):
        label = QLabel("Любимые песни")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        scroll, self.liked_track_layout = self._create_home_scroll_row()
        self.basic_layout.addWidget(scroll)
        self.basic_layout.addSpacing(52)

    def liked_track_list(self):
        self.liked_tracks = []

    def like_button(self):
        self.like_but = QPushButton("♡")
        self.like_but.setFixedSize(38, 38)
        self.like_but.setCursor(Qt.CursorShape.PointingHandCursor)

        self.buttons.addWidget(self.like_but)
        self.like_but.clicked.connect(self.toggle_like)
        self.update_like_button()

    def update_like_button(self):
        liked = hasattr(self, "current_track") and self.current_track in self.liked_tracks
        if liked:
            self.like_but.setText("♥")
            self.like_but.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #ff4d6d;
                font-size: 18px;
                border: none;
                border-radius: 18px;
            }
            QPushButton:hover {
                background-color: transparent;
                color: #ff758f;
            }
            QPushButton:pressed {
                background-color: transparent;
            }
            """)
        else:
            self.like_but.setText("♡")
            self.like_but.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #d4d4d4;
                font-size: 18px;
                border: none;
                border-radius: 18px;
            }
            QPushButton:hover {
                background-color: transparent;
                color: white;
            }
            QPushButton:pressed {
                background-color: transparent;
            }
            """)

    def toggle_like(self):
        if self.current_track in self.liked_tracks:
            self.liked_tracks.remove(self.current_track)
        else:
            self.liked_tracks.append(self.current_track)
        
        self.update_like_button()
        self.render_liked_track()
        self.sync_library()

    def render_liked_track(self):
        layout = self.liked_track_layout
        while layout.count() > 1:
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for track in self.liked_tracks:
            layout.insertWidget(layout.count() - 1, self.recently_card(track))

        self.liked_track_layout.addStretch()

    def recently_playlist(self):
        label = QLabel("Недавние Плейлисты")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        scroll, self.recently_playlist_layout = self._create_home_scroll_row()
        self.basic_layout.addWidget(scroll)
        self.basic_layout.addSpacing(52)

    def liked_playlist(self):
        label = QLabel("Любимые Плейлисты")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        scroll, self.liked_playlist_layout = self._create_home_scroll_row()
        self.basic_layout.addWidget(scroll)
        self.basic_layout.addStretch()

    def init_playlists(self):
        self.playlists = [
            {
                "title": "Короткий микс",
                "cover": "assets/kot.jpg",
                "tracks": [self.track[0], self.track[1]],
            },
            {
                "title": "zhanulka",
                "cover": "assets/golaya.jpg",
                "tracks": [self.track[3], self.track[4]],
            },
        ]

        self.active_queue = self.track

    def playlist_card(self, playlist):
        btn = QPushButton()
        btn.setFixedSize(180, 220)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #181818;
                border-radius: 10px;
                border: none;
            }
            QPushButton:hover {
                background-color: #282828;
            }
        """)

        layout = QVBoxLayout(btn)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(6)

        cover = QLabel()
        pixmap = QPixmap(playlist["cover"])
        scaled = pixmap.scaled(
            160, 160,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation,
        )
        cover.setPixmap(scaled)
        cover.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel(playlist["title"])
        title.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")

        count = QLabel(f"Треков: {len(playlist['tracks'])}")
        count.setStyleSheet("color: grey; font-size: 12px;")

        layout.addWidget(cover)
        layout.addWidget(title)
        layout.addWidget(count)

        btn.clicked.connect(lambda checked=False, p=playlist: self.play_playlist(p))
        return btn

    def render_playlists(self):
        layout = self.recently_playlist_layout
        while layout.count() > 1:
            item = layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for playlist in self.playlists:
            layout.insertWidget(layout.count() - 1, self.playlist_card(playlist))

        self.recently_playlist_layout.addStretch()

    def play_playlist(self, playlist):
        if not playlist["tracks"]:
            return
        self.active_queue = playlist["tracks"]
        self.track_index = 0
        self.apply_track()
        self.music.play()
        self.mus_but.setText("⏸")

    def sync_library(self):
        # Недавно игравшие
        self.library_page.clear_section("recent")
        for track in self.recent_track:
            self.library_page.add_card("recent", self.recently_card(track))

        # Лайкнутые
        self.library_page.clear_section("liked")
        for track in self.liked_tracks:
            self.library_page.add_card("liked", self.recently_card(track))

        # История
        self.library_page.clear_section("history")
        for track in self.history_items:
            self.library_page.add_card("history", self.recently_card(track))

        self.library_page.clear_section("playlists")
        for playlist in self.playlists:
            self.library_page.add_card("playlists", self.playlist_card(playlist))

        self.apply_search(self.search_input.text())

    def dowload_button(self):
        self.dowload_page = DowloadPage(on_add_track=self.add_new_track)
        self.stack.addWidget(self.dowload_page)

        self.dowload_but = QPushButton("Загрузить")
        self.dowload_but.setFixedSize(110, 30)
        self.dowload_but.setStyleSheet("color: white; font-weight: bold; font-size: 18px; border-radius: 8px;")

        insert_index = max(0, self.nav_row.count() - 1)
        self.nav_row.insertWidget(insert_index, self.dowload_but)

        self.dowload_but.clicked.connect(self.ondowload)

    def add_new_track(self, track: dict):
        self.track.append(track)
        self.recent_track.insert(0, track)
        self.render_recent_track()
        self.sync_library()

    def _create_home_scroll_row(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        content = QWidget()
        content.setMinimumWidth(0)
        content.setStyleSheet("background: transparent;")
        row_layout = QHBoxLayout(content)
        row_layout.setContentsMargins(0, 0, 0, 0)
        row_layout.setSpacing(12)
        row_layout.addStretch()

        scroll.setWidget(content)
        return scroll, row_layout

class LibraryPage(QWidget):
    LIB_BTN_QSS = """
    QPushButton {
        background-color: transparent;
        color: #9e9e9e;
        font-weight: bold;
        font-size: 24px;
        border: none;
        border-radius: 8px;
        padding: 4px 10px;
    }
    QPushButton:hover {
        color: #dcdcdc;
        background-color: transparent;
    }
    QPushButton[active="true"] {
        color: white;
    }
    QPushButton[active="true"]:hover {
        color: white;
        background-color: transparent;
    }
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.lib_nav_buttons = {}
        self.active_filter = "all"

        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 12, 0, 0)
        root_layout.setSpacing(16)

        filters_layout = QHBoxLayout()
        filters_layout.setSpacing(56)

        filter_defs = [
            ("all", "Все"),
            ("recent", "Недавно игравшие"),
            ("liked", "Лайкнутые"),
            ("playlists", "Плейлисты"),
            ("history", "История"),
        ]

        self.filter_buttons = {}
        for key, title in filter_defs:
            btn = QPushButton(title)
            btn.setMinimumHeight(36)
            self.register_nav_button(key, btn, callback=lambda k=key: self.toggle_filter(k))
            filters_layout.addWidget(btn)
            self.filter_buttons[key] = btn

        self.set_active_nav("all")

        filters_layout.addStretch()
        root_layout.addLayout(filters_layout)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QScrollArea.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        content = QWidget()
        content.setStyleSheet("background: transparent;")
        self.sections_layout = QVBoxLayout(content)
        self.sections_layout.setContentsMargins(0, 0, 8, 0)
        self.sections_layout.setSpacing(20)

        self.sections = {
            "recent": self._create_section("Недавно игравшие"),
            "liked": self._create_section("Лайкнутые"),
            "playlists": self._create_section("Плейлисты"),
            "history": self._create_section("История"),
        }

        for section_box in self.sections.values():
            self.sections_layout.addWidget(section_box)

        self.sections_layout.addStretch()
        scroll.setWidget(content)
        root_layout.addWidget(scroll)

    def _create_section(self, title: str) -> QWidget:
        box = QWidget()
        box.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(box)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)

        label = QLabel(title)
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        layout.addWidget(label)

        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(12)
        cards_layout.addStretch()
        layout.addLayout(cards_layout)

        box.cards_layout = cards_layout
        return box

    def toggle_filter(self, key: str):
        if key != "all" and self.active_filter == key:
            self.active_filter = "all"
        else:
            self.active_filter = key

        for sec_key, sec_widget in self.sections.items():
            sec_widget.setVisible(self.active_filter in ("all", sec_key))

        # Подсвечиваем актуальную кнопку фильтра (включая возврат на "all")
        self.set_active_nav(self.active_filter)

    def add_card(self, section_key: str, card_widget: QWidget):
        sec = self.sections.get(section_key)
        if sec:
            idx = max(0, sec.cards_layout.count() - 1)
            sec.cards_layout.insertWidget(idx, card_widget)

    def clear_section(self, section_key: str):
        sec = self.sections.get(section_key)
        if not sec:
            return
        layout = sec.cards_layout
        while layout.count() > 1:
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def register_nav_button(self, key, button, callback=None):
        if button is None:
            return
        button.setProperty("active", "false")
        button.setCursor(Qt.CursorShape.PointingHandCursor)
        button.setStyleSheet(self.LIB_BTN_QSS)
        self.lib_nav_buttons[key] = button

        def on_click():
            self.set_active_nav(key)
            if callable(callback):
                callback()

        button.clicked.connect(on_click)

    def set_active_nav(self, active_key):
        for key, btn in self.lib_nav_buttons.items():
            if btn is None:
                continue
            btn.setProperty("active", "true" if key == active_key else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)
            btn.update()

class DowloadPage(QWidget):
    def __init__(self, on_add_track=None):
        super().__init__()
        self.on_add_track = on_add_track
        self.setStyleSheet("background-color: #121212;")

        self.root = QVBoxLayout(self)
        self.root.setContentsMargins(24, 24, 24, 24)
        self.root.setSpacing(16)

        title = QLabel("Загрузить песню из файла")
        title.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
        self.root.addWidget(title)

        form = QFormLayout()
        form.setSpacing(12)

        input_style = (
            "background-color: #202020; color: white; "
            "border-radius: 6px; padding: 8px 10px; font-size: 14px;"
        )
        btn_style = (
            "background-color: #282828; color: white; "
            "border-radius: 6px; padding: 8px 14px; font-size: 14px; font-weight: bold;"
        )

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("Название трека")
        self.title_input.setStyleSheet(input_style)

        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("Исполнитель")
        self.author_input.setStyleSheet(input_style)

        audio_row = QHBoxLayout()
        self.audio_input = QLineEdit()
        self.audio_input.setPlaceholderText("Путь к файлу")
        self.audio_input.setStyleSheet(input_style)
        audio_btn = QPushButton("Файл")
        audio_btn.setStyleSheet(btn_style)
        audio_btn.clicked.connect(self.pick_audio)
        audio_row.addWidget(self.audio_input)
        audio_row.addWidget(audio_btn)

        cover_row = QHBoxLayout()
        self.cover_input = QLineEdit()
        self.cover_input.setPlaceholderText("Обложка (не обязательно)")
        self.cover_input.setStyleSheet(input_style)
        cover_btn = QPushButton("Картинка")
        cover_btn.setStyleSheet(btn_style)
        cover_btn.clicked.connect(self.pick_cover)
        cover_row.addWidget(self.cover_input)
        cover_row.addWidget(cover_btn)

        form.addRow(self.title_input)
        form.addRow(self.author_input)
        form.addRow(audio_row)
        form.addRow(cover_row)

        self.root.addLayout(form)

        self.status_label = QLabel("")
        self.status_label.setStyleSheet("color: grey; font-size: 16px;")
        self.root.addWidget(self.status_label)

        add_btn = QPushButton("Добавить в плеер")
        add_btn.setFixedWidth(200)
        add_btn.setStyleSheet(
            "background-color: white; color: black; "
            "border-radius: 8px; padding: 10px 16px; font-size: 18px; font-weight: bold;"
        )
        add_btn.clicked.connect(self.submit_track)
        self.root.addWidget(add_btn)

        self.root.addStretch()

    def set_status(self, text: str, color: str = "grey"):
        self.status_label.setStyleSheet(f"color: {color}; font-size: 16px;")
        self.status_label.setText(text)

    def hideEvent(self, event):
        self.set_status("")
        super().hideEvent(event)

    def _field_label(self, text: str) -> QLabel:
        lbl = QLabel(text)
        lbl.setStyleSheet("color: white; font-size: 14px; font-weight: bold;")
        return lbl

    def pick_audio(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Выбрать аудиофайл",
            "",
            "Аудиофайлы (*.mp3 *.wav *.ogg *.flac *.m4a);;Все файлы (*)",
        )
        if path:
            self.audio_input.setText(path)

    def pick_cover(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Выбрать обложку",
            "",
            "Изображения (*.jpg *.jpeg *.png *.webp);;Все файлы (*)",
        )
        if path:
            self.cover_input.setText(path)

    def submit_track(self):
        audio = self.audio_input.text().strip()
        if not audio:
            self.set_status("Укажи путь к аудиофайлу.", "red")
            return

        title = self.title_input.text().strip() or audio.split("/")[-1].rsplit(".", 1)[0]
        author = self.author_input.text().strip() or "Неизвестный исполнитель"
        cover = self.cover_input.text().strip() or "assets/nakolki.jpg"

        track = {
            "title": title,
            "author": author,
            "audio": audio,
            "cover": cover,
        }

        if self.on_add_track:
            self.on_add_track(track)

        self.title_input.clear()
        self.author_input.clear()
        self.audio_input.clear()
        self.cover_input.clear()
        self.set_status(f"Добавлено: {title}", "green")

app = QApplication(sys.argv)

win = HomePage()
win.show()

sys.exit(app.exec())