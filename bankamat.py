from ranglar import qizil_rang, yashil_rang, sariq_rang

def pin_qoyish():
    while True:
        pin = input("PIN qo'ying: ")
        if len(pin) == 4 and pin.isnumeric():
            return pin
        else:
            print(qizil_rang("PIN qonunga zid, qayta urinib ko'ring"))

def balans_korish(balans):
    print(f"Sizning balansingiz: {balans} so'm")
    return balans

def pul_qoshish(balans):
    miqdor = input("Qancha qo'shmoqchisiz? ")
    if miqdor.isnumeric():
        miqdor = int(miqdor)
        balans += miqdor
        print(yashil_rang(f"Pul muvaffaqiyatli qo'shildi. Hozirgi balans: {balans} so'm"))
    else:
        print(qizil_rang("Iltimos, raqam kiriting!"))
    return balans

def pul_yechish(balans):
    miqdor = input("Qancha yechmoqchisiz? ")
    if miqdor.isnumeric():
        miqdor = int(miqdor)
        if miqdor <= balans:
            balans -= miqdor
            print(yashil_rang(f"Pul muvaffaqiyatli yechildi. Hozirgi balans: {balans} so'm"))
        else:
            print(sariq_rang("Balans yetarli emas!"))
    else:
        print(qizil_rang("Iltimos, raqam kiriting!"))
    return balans

def parol_tekshirish():
    urinish = 3
    while urinish > 0:
        kirit = input('PIN kodni kiriting: ')
        if kirit == PIN:
            print('PIN to\'g\'ri. Xush kelibsiz!')
            return True
        else:
            urinish -= 1
            print(qizil_rang(f'Noto\'g\'ri PIN! Qolgan urinishlar: {urinish}'))
    print(sariq_rang('Karta bloklandi!'))
    return False

def pin_ozgartirish():
    global PIN
    eski_pin = input('Eski PINni kiriting: ')
    if eski_pin == PIN:
        yangi_pin = input('Yangi PINni kiriting (4 xonali): ')
        if yangi_pin.isnumeric() and len(yangi_pin) == 4:
            tasdiq = input("Yangi PINni qayta kiriting: ")
            if yangi_pin == tasdiq:
                PIN = yangi_pin
                print(yashil_rang("PIN muvaffaqiyatli o'zgartirildi ✅"))
            return qizil_rang("PINlar mos kelmadi!")
        return qizil_rang('PIN 4 xonali raqam bo\'lishi kerak!')
    return qizil_rang('Eski PIN noto\'g\'ri!')

def bankomat():
    global PIN
    PIN = pin_qoyish()
    if not parol_tekshirish():
        return sariq_rang('Tizimga kirish rad etildi.')
    balans = 0
    while True:
        print("\nBankomatga xush kelibsiz!")
        print("1. Balansni ko'rish")
        print("2. Pul qo'shish")
        print("3. Pul yechish")
        print("4. PINni o\'zgartirish")
        print("5. Chiqish")
        tanlov = input("Amalni tanlang (1-5): ")
        if tanlov == "1":
            balans = balans_korish(balans)
        elif tanlov == "2":
            balans = pul_qoshish(balans)
        elif tanlov == "3":
            balans = pul_yechish(balans)
        elif tanlov == "4":
            print(pin_ozgartirish())
        elif tanlov == "5":
            return "Bankomatdan chiqildi. Xayr!"
        else:
            print(qizil_rang("Noto'g'ri tanlov! Iltimos, 1-5 orasidan tanlang."))

if __name__ == "__main__":
    print(bankomat())
