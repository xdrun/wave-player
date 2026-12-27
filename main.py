import sys
from PySide6.QtWidgets import QWidget, QFrame,  QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider, QLineEdit, QStackedWidget, QMenu
from PySide6.QtCore import Qt, QUrl
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtGui import QPixmap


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
        self.help_button()
        self.main_label()
        self.photo_music()
        self.main_music()
        self.tracks()
        self.volume_slider()
        self.progress_slider()
        self.music_button()
        self.widgetstack()
        self.home_button()
        self.search_bar()
        self.home_layout()
        self.recently_track(self.track)
        self.liked_track_list()
        self.like_button()
        self.history_track()
        self.apply_track()
        self.liked_track()
        self.recently_playlist()
        self.liked_playlist()

        self.card_layout.addStretch()

    def home_button(self):
        self.left_button = QVBoxLayout()
        self.left_button.setContentsMargins(80, 24, 24, 0)
        self.left_button.setSpacing(12)

        self.nav_row = QHBoxLayout()
        self.nav_row.setSpacing(10)

        self.h_but = QPushButton("Главная")
        self.h_but.setFixedSize(80,30)
        self.h_but.setStyleSheet("color: white; font-weight: bold; font-size: 18px; border-radius: 8px;")

        self.library_but = QPushButton("Библиотека")
        self.library_but.setFixedSize(110,30)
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

    def widgetstack(self):
        self.stack = QStackedWidget()
        self.home_page = QWidget()
        self.library_page = LibraryPage()

        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.library_page)
        self.stack.setCurrentWidget(self.home_page)

    def onhome(self):
        self.stack.setCurrentWidget(self.home_page)

    def onlibrary(self):
        self.stack.setCurrentWidget(self.library_page)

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
                     ]

    def apply_track(self):
        self.current_track = self.track[self.track_index]
        self.title_label.setText(self.current_track["title"])
        self.author_label.setText(self.current_track["author"])
        pixmap = QPixmap(self.current_track["cover"])
        scaled = pixmap.scaled(360, 360, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover_label.setPixmap(scaled)
        self.music.setSource(QUrl.fromLocalFile(self.current_track["audio"]))


        self.move_recently(self.current_track)   
        self.update_like_button()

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
        self.help_menu.setStyleSheet("background-color: #181818; color: white")
        setting_action = self.help_menu.addAction("Настройки")
        language_action = self.help_menu.addAction("Язык")

        setting_action.triggered.connect(self.open_setting)
        language_action.triggered.connect(self.change_language)

        self.help_but.clicked.connect(self.open_help_menu)

    def open_help_menu(self):
        self.help_menu.exec(self.help_but.mapToGlobal(self.help_but.rect().bottomLeft()))

    def open_setting(self):
        pass

    def change_language(self):
        pass

    def history_track(self):
        self.history_items = []

    def add_history(self, track):
        self.history_items = [
            item for item in self.history_items
            if not (item["title"] == track["title"] and item["author"] == track["author"])
        ]
        self.history_items.insert(0, track)
        self.render_history()
        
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
        self.title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: white;")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.author_label = QLabel()
        self.author_label.resize(420, 220)
        self.author_label.setStyleSheet("font-size: 14px; font-weight: bold; color: grey;")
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
        self.back_but.setFixedSize(48, 48)
        self.back_but.setStyleSheet("border-radius: 24px; background-color: white; color: black;")

        self.next_but = QPushButton("⏭")
        self.next_but.setFixedSize(48, 48)
        self.next_but.setStyleSheet("border-radius: 24px; background-color: white; color: black;")

        self.mus_but = QPushButton("▶")
        self.mus_but.setFixedSize(64,64)
        self.mus_but.setStyleSheet("border-radius: 32px; background-color: white; color: black;")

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
        self.track_index = (self.track_index - 1) % len(self.track)
        self.apply_track()


    def next_button(self):
        self.track_index = (self.track_index + 1) % len(self.track)
        self.apply_track()


    def volume_change(self, value):
        self.audio_output.setVolume(value / 100)
        self.vol_label.setText(f"{value}%")

    def volume_slider(self):
        self.vol_layout = QHBoxLayout()
        self.v_slider = QSlider(Qt.Orientation.Horizontal)
        self.v_slider.setRange(0, 100)
        self.v_slider.setValue(50)
        self.v_slider.valueChanged.connect(self.volume_change)
        self.v_slider.setFixedWidth(360)
        self.card_layout.addWidget(self.v_slider, alignment=Qt.AlignmentFlag.AlignCenter)
        self.v_slider.setStyleSheet("color: white;")

        self.vol_label = QLabel("50%")
        self.vol_label.setFixedWidth(42)
        self.vol_label.setAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
        self.vol_label.setStyleSheet("color: white;")

        self.vol_layout.addWidget(self.v_slider)
        self.vol_layout.addWidget(self.vol_label)
        self.card_layout.addLayout(self.vol_layout)

    def photo_music(self):
        self.ph_mus = QPixmap("assets/nakolki.jpg")
        self.cover_label = QLabel()

        self.scaled_pixmap = self.ph_mus.scaled(360, 360, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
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
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setFixedWidth(360)
        self.card_layout.addWidget(self.slider, alignment=Qt.AlignmentFlag.AlignCenter)
        self.slider.setStyleSheet("color: white;")

        time_layout = QHBoxLayout()
        time_layout.setContentsMargins(50, 0, 50, 0)

        self.time_current = QLabel("00:00")
        self.time_current.setStyleSheet("color: white; font-size: 12px;")

        self.time_total = QLabel("00:00")
        self.time_total.setStyleSheet("color: white; font-size: 12px;")

        time_layout.addWidget(self.time_current)
        time_layout.addStretch()
        time_layout.addWidget(self.time_total)

        self.card_layout.addLayout(time_layout)

        self.music.durationChanged.connect(self.update_duration)
        self.music.positionChanged.connect(self.update_position)
        self.slider.sliderMoved.connect(self.seek_position)

        self.card_layout.addStretch()
    
    def format_time(self, ms: int) -> str:
        if ms < 0:
            ms = 0
        total_sec = ms // 1000
        minutes = total_sec // 60
        seconds = total_sec % 60
        return f"{minutes:02d}:{seconds:02d}"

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
        
        self.recent_track_layout = QHBoxLayout()
        self.basic_layout.addLayout(self.recent_track_layout)
        self.basic_layout.addSpacing(52)

        self.recent_track = list(self.track)
        self.render_recent_track()

    def render_recent_track(self):
        while self.recent_track_layout.count():
            item = self.recent_track_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()
        
        for track in self.recent_track:
            card = self.recently_card(track)
            self.recent_track_layout.addWidget(card)
    
    def move_recently(self, track):
        if track in self.recent_track:
            self.recent_track.remove(track)
        self.recent_track.insert(0, track)
        self.render_recent_track()

    def liked_track(self):
        label = QLabel("Любимые песни")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)
        
        self.liked_track_layout = QHBoxLayout()
        self.basic_layout.addLayout(self.liked_track_layout)
        self.basic_layout.addSpacing(52)

    def liked_track_list(self):
        self.liked_tracks = []

    def like_button(self):
        self.like_but = QPushButton("♡")
        self.like_but.setFixedSize(38, 38)
        self.like_but.setStyleSheet("border-radius: 18px; color: white; background-color: #202020")

        self.buttons.addWidget(self.like_but)
        self.like_but.clicked.connect(self.toggle_like)

    def update_like_button(self):
        if self.current_track in self.liked_tracks:
            self.like_but.setText("♥")
        else:
            self.like_but.setText("♡")

    def toggle_like(self):
        if self.current_track in self.liked_tracks:
            self.liked_tracks.remove(self.current_track)
        else:
            self.liked_tracks.append(self.current_track)
        
        self.update_like_button()
        self.render_liked_track()

    def render_liked_track(self):
        while self.liked_track_layout.count():
            item = self.liked_track_layout.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        for track in self.liked_tracks:
            self.liked_track_layout.addWidget(self.recently_card(track))

        self.liked_track_layout.addStretch()

    def recently_playlist(self):
        label = QLabel("Недавние Плейлисты")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        self.recently_playlist_layout = QHBoxLayout()
        self.basic_layout.addLayout(self.recently_playlist_layout)
        self.basic_layout.addSpacing(52)

    def liked_playlist(self):
        label = QLabel("Любимые Плейлисты")
        label.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        self.basic_layout.addWidget(label, alignment=Qt.AlignmentFlag.AlignLeft)

        self.liked_playlist_layout = QHBoxLayout()
        self.basic_layout.addLayout(self.liked_playlist_layout)
        self.basic_layout.addStretch()

class LibraryPage(QWidget):
    
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: #121212;")

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(24, 24, 24, 24)

        self.label = QLabel("Библиотека")
        self.label.setStyleSheet("color: white; font-size: 24px; font-weight: bold;")
        self.layout.addWidget(self.label)
        self.layout.addStretch()

app = QApplication(sys.argv)

win = HomePage()
win.show()

sys.exit(app.exec())