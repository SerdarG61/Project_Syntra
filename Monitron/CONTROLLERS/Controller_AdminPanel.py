

class AdminPanelController:
    def __init__(self, modeldatabase, view):
        self.modeldatabase = modeldatabase
        self.view = view
        self.view.users_table.delete_row_signal.connect(self.handle_delete_user)

    def handle_delete_user(self, userid):
        print(f"User {userid} is deleted! ")
        self.modeldatabase.delete_user(userid)


