import time

class Track:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration
    def display_info(self):
        return f"'{self.title}' - {self.artist} ({self.duration} мин)"
    def play(self):
        print(f"играет: {self.display_info()}")

class PremiumTrack(Track):
    def __init__(self, title, artist, duration, quality="HQ"):
        super().__init__(title, artist, duration)
        self.quality = quality
    def play(self):
        print(f"играет (Премиум {self.quality}): {self.display_info()}")

class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []
    def add_track(self, track):
        self.tracks.append(track)
        print(f"Трек '{track.title}' добавлен в плейлист '{self.name}'.")
    def view_playlist(self):
        if not self.tracks:
            print(f"Плейлист '{self.name}' пока пуст.")
        else:
            print(f"\n-Плейлист: {self.name} -")
            for track in self.tracks: 
                print(track.display_info())
    def play_all(self):
        if not self.tracks:
            print(f"Нечего воспроизводить в плейлисте '{self.name}'.")
            return
        print(f"\n Запуск воспроизведения плейлиста '{self.name}'.")
        for track in self.tracks:
            track.play()
            time.sleep(1) 
        print("Воспроизведение завершено.")  
    
def main():
    my_playlist = Playlist(name="Мои любимые хиты")
    track1 = Track("Кириешки", "Оля", 6.0)
    track2 = PremiumTrack("Да", "Instasamka", 8.0, quality="FLAC")
    track3 = Track("Hotel California", "Eagles", 6.3)
    my_playlist.add_track(track1)
    my_playlist.add_track(track2)
    my_playlist.add_track(track3)
    while True:
        print("\n=== Меню Плеера ===")
        print("1. Посмотреть плейлист")
        print("2. Добавить новый трек")
        print("3. Воспроизвести весь плейлист")
        print("4. Выйти")
        choice = input("Выберите действие : ")
        if choice == '1':
            my_playlist.view_playlist()
        elif choice == '2':
            title = input("Введите название трека: ")
            artist = input("Введите исполнителя: ")
            try:
                duration = float(input("Введите длительность в минутах: "))
                is_premium = input("Это премиум-трек? (да/нет): ").lower()
                if is_premium == 'да' or is_premium == 'yes':
                    new_track = PremiumTrack(title, artist, duration)
                else:
                    new_track = Track(title, artist, duration)
                my_playlist.add_track(new_track)
            except ValueError:
                print("Ошибка: Некорректный формат длительности. Используйте число.")
        elif choice == '3':
            my_playlist.play_all()
        elif choice == '4':
            print("До свидания!")
            break 
        else:
            print("Неверный ввод. Пожалуйста, выберите число от 1 до 4.")

if __name__ == "__main__":
    main()

