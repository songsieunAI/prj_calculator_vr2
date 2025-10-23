import sys
from PyQt6.QtWidgets import QApplication, QMainWindow

# ui.py에서 Ui_MainWindow 클래스를 가져옵니다.
from ui import Ui_MainWindow

class CalculatorApp(QMainWindow):
    def __init__(self):
        """생성자: UI를 설정하고 시그널과 슬롯을 연결합니다."""
        super().__init__()

        # UI 클래스의 인스턴스를 생성합니다.
        self.ui = Ui_MainWindow()
        # setupUi 메서드를 호출하여 UI를 초기화합니다.
        self.ui.setupUi(self)

        # '더하기' 버튼(addButton)의 clicked 시그널을 _calculate 메서드(슬롯)에 연결합니다.
        self.ui.addButton.clicked.connect(self._calculate)

    def _calculate(self):
        """세 개의 입력창에서 숫자를 가져와 더한 후 결과를 레이블에 표시합니다."""
        total = 0
        try:
            # 각 QLineEdit 위젯에서 텍스트를 가져옵니다.
            num1_text = self.ui.numEdit1.text()
            num2_text = self.ui.numEdit2.text()
            num3_text = self.ui.numEdit3.text()

            # 입력이 비어있지 않으면 float으로 변환하여 더합니다. 비어있으면 0으로 처리합니다.
            num1 = float(num1_text) if num1_text else 0
            num2 = float(num2_text) if num2_text else 0
            num3 = float(num3_text) if num3_text else 0

            total = num1 + num2 + num3
            # 결과 레이블에 계산 결과를 설정합니다.
            self.ui.resultLabel.setText(f"결과: {total}")
        except ValueError:
            # 숫자로 변환할 수 없는 값이 입력된 경우 에러 메시지를 표시합니다.
            self.ui.resultLabel.setText("결과: 유효한 숫자를 입력하세요.")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = CalculatorApp()
    window.show()
    sys.exit(app.exec())
