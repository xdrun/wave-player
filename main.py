import sys
from PySide6.QtWidgets import QWidget, QApplication, QLabel, QVBoxLayout, QPushButton, QSlider
from PySide6.QtCore import Qt, QUrl
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtGui import QPixmap


class Window(QWidget):

    def __init__(self):
        super().__init__()
        self.resize(1200, 720)
        self.setWindowTitle("Sound Player")
        self.main_label()
        self.photo_music()
        self.main_music()
        self.progress_slider()
        self.music_button()


    def main_label(self):
        self.layout = QVBoxLayout()

        self.main_menu = QLabel("ONDA ANDAR - С888ОН.mp3")
        self.main_menu.resize(240, 120)
        self.main_menu.setStyleSheet("color: black;")
        self.main_menu.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.layout.addWidget(self.main_menu)
        self.setLayout(self.layout)

    def main_music(self):
        self.music = QMediaPlayer()
        self.audio_output = QAudioOutput()

        self.music.setSource(QUrl.fromLocalFile("assets/nakolki.mp3"))
        self.audio_output.setVolume(0.5)
        self.music.setAudioOutput(self.audio_output)
        self.music.playbackState()

    def music_button(self):
        self.mus_but = QPushButton("▶")
        self.mus_but.setFixedSize(48,48)
        self.mus_but.setStyleSheet("border-radius: 24px; background-color: black; color: white;")
        self.layout.addWidget(self.mus_but, alignment=Qt.AlignmentFlag.AlignCenter)
        self.mus_but.clicked.connect(self.toggle_play)

    def toggle_play(self):
        if self.music.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.music.pause()
            self.mus_but.setText("▶")
        else:
            self.music.play()
            self.mus_but.setText("⏸")

    def photo_music(self):
        self.ph_mus = QPixmap("assets/nakolki.jpg")
        self.cover_label = QLabel()

        self.scaled_pixmap = self.ph_mus.scaled(280, 280, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        self.cover_label.setPixmap(self.scaled_pixmap)
        self.layout.addWidget(self.cover_label, alignment=Qt.AlignmentFlag.AlignCenter)
   
    def update_duration(self, duration):
        self.slider.setRange(0, duration)

    def update_position(self, position):
        self.slider.setValue(position)

    def seek_position(self, position):
        self.music.setPosition(position)

    def progress_slider(self):
        self.slider = QSlider(Qt.Orientation.Horizontal)
        self.slider.setFixedWidth(280)
        self.layout.addWidget(self.slider, alignment=Qt.AlignmentFlag.AlignCenter)

        self.music.durationChanged.connect(self.update_duration)
        self.music.positionChanged.connect(self.update_position)
        self.slider.sliderMoved.connect(self.seek_position)

app = QApplication(sys.argv)

win = Window()
win.show()

sys.exit(app.exec())