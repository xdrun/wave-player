import sys
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QVBoxLayout, QHBoxLayout, QPushButton, QSlider, QLineEdit
from PySide6.QtCore import Qt, QUrl
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtGui import QPixmap


class Window(QWidget):

    def __init__(self):
        super().__init__()
        self.resize(1200, 720)
        self.setWindowTitle("Sound Player")
        self.setStyleSheet("background-color: #121212;")
        self.layoutV = QVBoxLayout()
        self.layoutH = QHBoxLayout()

        self.main_cont()
        self.main_label()
        self.photo_music()
        self.main_music()
        self.tracks()
        self.apply_track()
        self.volume_slider()
        self.progress_slider()
        self.music_button()
        self.home_button()
        self.search_bar()

        self.card_layout.addStretch()

    def home_button(self):
        self.left_button = QVBoxLayout()
        self.left_button.setContentsMargins(240, 24, 24, 0)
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
        self.left_button.addStretch()

        self.layoutH.addLayout(self.left_button)
        self.layoutH.addStretch()
        self.layoutH.addWidget(self.widget)
    
    def search_bar(self):
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Поиск..")
        self.search_input.setFixedSize(320, 34)
        self.search_input.setStyleSheet("background-color: #202020; color: white; border-radius: 4px; padding: 0 10px; font-size: 14px")

        self.nav_row.addWidget(self.search_input)
        self.nav_row.addStretch()

    def tracks(self):
        self.track_index = 0
        self.track = [
            {
          "title": "Ты похож на кота - ШГШ",
          "audio": "assets/kot.mp3",
          "cover": "assets/kot.jpg",
             },
             {
          "title": "С888ОН - Онда Андар",
          "audio": "assets/nakolki.mp3",
          "cover": "assets/nakolki.jpg",
             },
             {
          "title": "Ван Хельсинг - Королевский17",
          "audio": "assets/vanhelsing.mp3",
          "cover": "assets/vanhelsing.jpg",
              },
                     ]

    def apply_track(self):
        self.current_track = self.track[self.track_index]
        self.main_menu.setText(self.current_track["title"])
        pixmap = QPixmap(self.current_track["cover"])
        scaled = pixmap.scaled(360, 360, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover_label.setPixmap(scaled)
        self.music.setSource(QUrl.fromLocalFile(self.current_track["audio"]))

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

    def main_label(self):
        self.main_menu = QLabel()
        self.main_menu.resize(420, 220)
        self.main_menu.setStyleSheet("font-size: 16px; font-weight: bold; color: white;")
        self.main_menu.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.card_layout.addWidget(self.main_menu)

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

app = QApplication(sys.argv)

win = Window()
win.show()

sys.exit(app.exec())