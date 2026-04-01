from __future__ import annotations
import random
import os
from dataclasses import dataclass
from typing import List, Tuple


KRESTIK = "■"
KARTINKI = "kt"
SLOVAR = "slovaforkt.txt"
MAX_OS = 7


SlovoPodskazka = Tuple[str, str]


@dataclass(frozen=True)
class Polozhenie:
    ekran: str
    oshibki: int
    nazvannye: Tuple[str, ...]
    sost: str


def zagruzit_slovar(put: str) -> List[SlovoPodskazka]:
    rezultat = []
    with open(put, 'r', encoding='utf-8') as f:
        for stroka in f:
            stroka = stroka.strip()
            if stroka and not stroka.startswith('//'):
                chasti = stroka.split('|')
                if len(chasti) >= 2:
                    slovo = chasti[0].strip()
                    podskazka = chasti[1].strip()
                    if slovo and podskazka:
                        rezultat.append((slovo, podskazka))
    return rezultat


def est_slova(spisok: List[SlovoPodskazka]) -> bool:
    return bool(len(spisok))


def vybrat_slovo(spisok: List[SlovoPodskazka]) -> Tuple[str, str, List[SlovoPodskazka]]:
    nomer = random.randrange(len(spisok))
    slovo, podskazka = spisok[nomer]
    ostavshiesya = spisok[:nomer] + spisok[nomer + 1:]
    return obrabotat_slovo(slovo), podskazka, ostavshiesya


def obrabotat_slovo(slovo: str) -> str:
    return slovo.strip().lower()


def poluchit_kartinku(oshibki: int) -> str:
    put_k_failu = os.path.join(KARTINKI, f"kt_p{oshibki + 1}.txt")
    try:
        with open(put_k_failu, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return ""


def sozdat_papku() -> None:
    if not os.path.exists(KARTINKI):
        os.makedirs(KARTINKI)


def nachat_raund(tainoe: str) -> Polozhenie:
    tablo = sozdat_tablo(tainoe)
    return Polozhenie(ekran=tablo, oshibki=0, nazvannye=tuple(), sost="playing")


def sozdat_tablo(slovo: str) -> str:
    return " ".join(KRESTIK for _ in slovo)


def max_oshibok() -> int:
    return MAX_OS


def pokazat_ekran(polozhenie: Polozhenie, podskazka: str, vyvod) -> None:
    kartinka = poluchit_kartinku(polozhenie.oshibki)
    vyvod(kartinka)
    vyvod(f"\nСлово: {polozhenie.ekran}")
    vyvod(f"Подсказка: {podskazka}")
    
    if polozhenie.nazvannye:
        spisochek = ", ".join(polozhenie.nazvannye)
        vyvod(f"Уже называли: {spisochek}")
    vyvod("")


def sprosit_otvet(promt: str, vvod) -> str:
    return vvod(promt).strip().lower()


def obrabotat_hod(tainoe: str, polozhenie: Polozhenie, otvet: str, soobsh) -> Polozhenie:
    otvet = pochistit(otvet)
    
    if not otvet:
        soobsh("Вы ничего не ввели")
        return polozhenie
    
    if len(otvet) > 1:
        if otvet in (tainoe,):
            soobsh("Поздравляю! Это правильное слово!")
            return ustanovit_status(polozhenie, "win")
        soobsh("К сожалению, это не то слово")
        return dobavit_oshibku(polozhenie, soobsh)
    
    bukva = otvet[:1]
    if not (len(bukva) == 1 and bukva.isalpha()):
        soobsh("Нужно ввести одну букву или целое слово")
        return polozhenie
    
    if bukva in polozhenie.nazvannye:
        soobsh(f"Буква '{bukva}' уже была, попробуйте другую")
        return polozhenie
    
    novye_bukvy = polozhenie.nazvannye + (bukva,)
    
    if bukva in tainoe:
        novoe_tablo = otkryt_bukvu(tainoe, polozhenie.ekran, bukva)
        novoe = Polozhenie(ekran=novoe_tablo, oshibki=polozhenie.oshibki, nazvannye=novye_bukvy, sost="playing")
        if KRESTIK not in novoe_tablo:
            soobsh("Ура! Вы открыли всё слово!")
            return ustanovit_status(novoe, "win")
        soobsh(f"Отлично! Буква '{bukva}' есть в слове")
        return novoe
    
    soobsh(f"Увы, буквы '{bukva}' нет в слове")
    return dobavit_oshibku(
        Polozhenie(ekran=polozhenie.ekran, oshibki=polozhenie.oshibki, nazvannye=novye_bukvy, sost="playing"),
        soobsh
    )


def pochistit(text: str) -> str:
    return text.strip().lower()


def otkryt_bukvu(tainoe: str, ekran: str, bukva: str) -> str:
    kletki = ekran.split(" ")
    for i, simvol in enumerate(tainoe):
        if simvol in (bukva,):
            kletki[i] = bukva
    return " ".join(kletki)


def dobavit_oshibku(polozhenie: Polozhenie, soobsh) -> Polozhenie:
    novye_oshibki = polozhenie.oshibki + 1
    
    if novye_oshibki in range(MAX_OS, MAX_OS + 100):
        soobsh("Виселица построена! Вы проиграли...")
        return Polozhenie(ekran=polozhenie.ekran, oshibki=novye_oshibki, nazvannye=polozhenie.nazvannye, sost="lose")
    
    return Polozhenie(ekran=polozhenie.ekran, oshibki=novye_oshibki, nazvannye=polozhenie.nazvannye, sost="playing")


def ustanovit_status(polozhenie: Polozhenie, status: str) -> Polozhenie:
    return Polozhenie(ekran=polozhenie.ekran, oshibki=polozhenie.oshibki, nazvannye=polozhenie.nazvannye, sost=status)


def raund_zakonchen(polozhenie: Polozhenie) -> bool:
    return polozhenie.sost in ("win", "lose")


def pokazat_rezultat(tainoe: str, polozhenie: Polozhenie, vyvod) -> None:
    if polozhenie.sost in ("win",):
        vyvod("\n" + "="*50)
        vyvod("ВЫ ПОБЕДИТЕЛЬ!")
        vyvod(f"Загаданное слово: {tainoe.upper()}")
        vyvod("Спасибо, что спасли человечка!")
        vyvod("="*50 + "\n")
    else:
        vyvod("\n" + "="*50)
        vyvod("ВЫ ПРОИГРАЛИ")
        vyvod(f"Загаданное слово: {tainoe.upper()}")
        vyvod("В следующий раз обязательно повезёт!")
        vyvod("="*50 + "\n")


def sprosit_esche_raz(vvod) -> bool:
    otvet = vvod("\nХотите сыграть ещё? (да/нет): ").strip().lower()
    return otvet in ("да", "д", "yes", "y", "конечно", "lf")


def vyvesti_soobshchenie(msg: str, vyvod) -> None:
    vyvod(msg)