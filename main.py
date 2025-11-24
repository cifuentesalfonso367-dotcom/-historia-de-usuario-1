from pages.menupage import menu
import data.data as db


def runapp():
    db.cargar_datos()
    menu()

runapp()
    