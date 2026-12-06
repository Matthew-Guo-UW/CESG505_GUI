from PhoneValidator import PhoneValidator
from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox, QHBoxLayout, QMessageBox
from datetime import date

class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.on_print_clicked()
        self.show()

    def initUI(self):

        self.resize(500, 200)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects
        lyt = QGridLayout(self)

        # .. first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # .. second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # .. third row
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # .. forth row
        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # .. fifth row
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        self.phone_validator = PhoneValidator(self)
        self.LE_phone.setValidator(self.phone_validator)
        lyt.addWidget(self.LE_phone, 4, 1)

        # .. sixth row
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1)

        # .. seventh row
        LB_DOB = QLabel("DOB:")
        lyt.addWidget(LB_DOB, 6, 0)

        self.CB_year = QComboBox()
        for i in range(1926, 2026):
            self.CB_year.addItem(str(i))

        self.CB_month = QComboBox()
        for i in range(1, 13):
            self.CB_month.addItem(str(i))

        self.CB_day = QComboBox()
        for i in range(1, 32):
            self.CB_day.addItem(str(i))

        DOB_lyt = QHBoxLayout()

        DOB_lyt.addWidget(self.CB_year)
        DOB_lyt.addWidget(self.CB_month)
        DOB_lyt.addWidget(self.CB_day)

        lyt.addLayout(DOB_lyt, 6, 1)

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 8, 1)

        # print button

        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 7, 0, 1, 2)

        PB_print.clicked.connect(self.show_message)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.textEdited.connect(self.on_print_clicked)
        self.LE_email.textEdited.connect(self.on_print_clicked)
        year = self.CB_year.currentText()
        month = self.CB_month.currentText()
        day = self.CB_day.currentText()

    def calculate_age(self):

        year = int(self.CB_year.currentText())
        month = int(self.CB_month.currentText())
        day = int(self.CB_day.currentText())

        today = date.today()

        age = today.year - year

        if (today.month, today.day) < (month, day):
            age -= 1

        return age

    def set_defaults(self):
        self.CB_year.setCurrentText("2000")
        self.CB_month.setCurrentText("1")
        self.CB_day.setCurrentText("1")
        pass

    def on_print_clicked(self):
        #print("print button clicked")
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self. LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        year = self.CB_year.currentText()
        month = self.CB_month.currentText()
        day = self.CB_day.currentText()
        age = self.calculate_age()

        card = f"""
Name:    {name}
Address: {address}
City:    {city},  {zip}
Phone:   {phone}
Email:   {email}
DOB =    {year}/{month}/{day}
Age:      {age}
"""
        #print(card)
        self.viewer.setText(card)

        return card

    def show_message(self):

        if not self.LE_phone.hasAcceptableInput():
            QMessageBox.warning(
                self,
                "Invalid Phone Number",
                "Please enter a 10-digit phone number."
            )

            return

        card = self.on_print_clicked()

        msg = QMessageBox(self)

        msg.setWindowTitle("Business Card")

        msg.setText(card)

        msg.setStandardButtons(QMessageBox.StandardButton.Ok)

        msg.exec()
