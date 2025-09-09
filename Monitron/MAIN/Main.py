import os
import sys
import ctypes
from PyQt6.QtWidgets import QMessageBox
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt


from views.View_Login import LoginView
from views.View_Register import RegisterView
from MODELS.Model_Database import Database
from CONTROLLERS.Alpha_Controller import AlphaController



class Main:
    def __init__(self):
        self.database = Database()

        self.dashboard_view = None
        self.login_view = LoginView()
        self.register_view = None

        self.login_view.register_btn.clicked.connect(self.show_register)
        self.login_view.login_btn.clicked.connect(self.handle_login)

        self.register_data = {}
        self.login_data ={}


    def get_login_inputs(self):
        #Fill dictionary with user input
        self.login_data = {
            'email' : self.login_view.email_input.text(),
            'password' : self.login_view.password_input.text()
        }
        return self.login_data


    def get_register_inputs(self):
        #Clean the dictionary of all previous data
        self.register_data = {}

        #Fill the dictionary with user input
        self.register_data = {
            'username': self.register_view.inputs['username'].text(),
            'email': self.register_view.inputs['email'].text(),
            'password': self.register_view.inputs['password'].text(),
            'confirm_password': self.register_view.inputs['confirm_password'].text(),
            'first_name': self.register_view.inputs['first_name'].text(),
            'last_name': self.register_view.inputs['last_name'].text(),
            # Nieuwe velden
            'street_name': self.register_view.inputs['street_name'].text(),
            'house_number': self.register_view.inputs['house_number'].text(),
            'zipcode': self.register_view.inputs['zipcode'].text(),
            'city': self.register_view.inputs['city'].text(),
            'country': self.register_view.inputs['country'].currentText()
        }
        return self.register_data


    def show_login(self):
        #Toon het inlogscherm
        self.login_view.show()

    def show_dashboard(self, user):
        # Create all other views with AlphaController and connect the logout button
        self.dashboard_view = AlphaController(user[0]['user_name'],user[0]['user_id'],user[0]['admin'])
        self.dashboard_view.homeView.logout_button.clicked.connect(self.handle_logout)

        self.dashboard_view.showMaximized()


    def show_register(self):
        #Toon registratiescherm
        if self.register_view is None:
            self.register_view = RegisterView()
        self.register_view.submit_btn.clicked.connect(self.handle_register)
        self.login_view.hide()
        self.register_view.show()



    def handle_login(self):
        #Verwerk inlogpoging
        self.login_data = self.get_login_inputs()

        user = self.database.check_user(self.login_data['email'], self.login_data['password'])

        if user:
            print(user)
            self.login_view.hide()
            self.show_dashboard(user)
        else:
            QMessageBox.warning(
                None,
                "Fout",
                "Onjuiste inloggegevens"
            )


    def handle_logout(self):
        #Verwerk uitloggen
        if self.dashboard_view:
            self.dashboard_view.close()
            self.dashboard_view = None

        self.login_view.show()
        QMessageBox.information(
            None,
            "Uitgelogd",
            "Je bent succesvol uitgelogd."
        )


    def handle_register(self):
        self.register_data = self.get_register_inputs()

        #Verwerk registratie met volledige validatie
        # Validatie
        errors = []
        required_fields = {
            'username': 'Gebruikersnaam',
            'email': 'Emailadres',
            'password': 'Wachtwoord',
            'confirm_password': 'Wachtwoordbevestiging',
            'street_name': 'Straatnaam',
            'house_number': 'Huisnummer',
            'city': 'Stad',
            'zipcode': 'Postcode',
            'country': 'Land'
        }

        for field, name in required_fields.items():
            if not self.register_data.get(field):
                errors.append(f"{name} is verplicht")

        if self.register_data['password'] != self.register_data['confirm_password']:
            errors.append("Wachtwoorden komen niet overeen")

        if errors:
            QMessageBox.warning(
                None,
                "Validatiefouten",
                "\n".join(errors)
            )
            return

        # Registratieproces
        if self.database.register(self.register_data):
            QMessageBox.information(
                None,
                "Succes",
                "Account succesvol aangemaakt!"
            )

            self.register_view.close()
            self.login_view.show()













#------------------MAIN------------------

os.environ["QT_QUICK_BACKEND"] = "software"  # Belangrijkste fix
os.environ["QT_ENABLE_HIGHDPI_SCALING"] = "1"

def main():
    if os.name == 'nt':
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID('Moneytron.1.0')

    app = QApplication(sys.argv)
    app.setAttribute(Qt.ApplicationAttribute.AA_UseSoftwareOpenGL)  # Software rendering


    main = Main()
    main.show_login()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()