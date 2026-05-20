from modules.admin import Admin

class AdminService:
    def __init__(self):
        self.admin = Admin("Admin", "admin@example.com", "admin")

    def login(self, password):
        return self.admin.login(password)
    
    def get_current_admin_info(self):
        return self.admin
