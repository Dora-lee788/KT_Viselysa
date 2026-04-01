from osnova import (
    zagruzit_slovar,
    est_slova,
    vybrat_slovo,
    nachat_raund,
    max_oshibok,
    pokazat_ekran,
    sprosit_otvet,
    obrabotat_hod,
    raund_zakonchen,
    pokazat_rezultat,
    sprosit_esche_raz,
    vyvesti_soobshchenie,
    sozdat_papku,
    SLOVAR
)


def zapustit_igru():
    print("\n" + "="*50)
    print("ДОБРО ПОЖАЛОВАТЬ В ИГРУ ВИСЕЛИЦА!")
    print("="*50)
    print("Правила игры:")
    print("- Называйте буквы, чтобы открыть слово")
    print("- Можете попробовать угадать слово целиком")
    print("- Каждая ошибка добавляет часть виселицы")
    print("- Постарайтесь спасти человечка!")
    print("="*50 + "\n")
    
    sozdat_papku()
    slovar = zagruzit_slovar(SLOVAR)
    maksimum = max_oshibok()
    prodolzhaem = True
    
    while prodolzhaem and est_slova(slovar):
        slovo, podskazka, slovar = vybrat_slovo(slovar)
        polozhenie = nachat_raund(slovo)
        
        print(f"\nОсталось неразгаданных слов: {len(slovar)}")
        
        while not raund_zakonchen(polozhenie):
            pokazat_ekran(polozhenie, podskazka, print)
            otvet_igroka = sprosit_otvet("\nВаш вариант: ", input)
            polozhenie = obrabotat_hod(slovo, polozhenie, otvet_igroka, lambda msg: vyvesti_soobshchenie(msg, print))
        
        pokazat_rezultat(slovo, polozhenie, print)
        
        if est_slova(slovar):
            prodolzhaem = sprosit_esche_raz(input)
        else:
            print("\nПоздравляем! Вы отгадали все слова!")
            prodolzhaem = False
    
    print("\n" + "="*50)
    print("Спасибо за игру! Возвращайтесь ещё!")
    print("="*50)


if __name__ == "__main__":
    zapustit_igru()