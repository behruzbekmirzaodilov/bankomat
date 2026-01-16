rang = "\033[0m"
qizil = "\033[31m"
yashil = "\033[32m"
sariq = "\033[33m"

def qizil_rang(text):
    natija = f'{qizil}{text}{rang}'
    return natija
def yashil_rang(text):
    natija = f'{yashil}{text}{rang}'
    return natija
def sariq_rang(text):
    natija = f'{sariq}{text}{rang}'
    return natija

if __name__ == "__main__":
    print(qizil_rang("Hello World"))
