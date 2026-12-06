from PyQt6.QtGui import QValidator


class PhoneValidator(QValidator):

    def validate(self, text, pos):

        if text == "":
            return QValidator.State.Intermediate, text, pos

        if not text.isascii() or not text.isdigit():
            return QValidator.State.Invalid, text, pos

        if len(text) < 10:
            return QValidator.State.Intermediate, text, pos

        if len(text) == 10:
            return QValidator.State.Acceptable, text, pos

        return QValidator.State.Invalid, text, pos