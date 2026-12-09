from tkinter import *
import AB
import D1

def start_program():
    # 파일 업로드 프로세스
    text = AB.uploadAndConvert_main()  # 파일 업로드 후, 파일 형식에 따라 텍스트로 변환하여 추출

    if not text:  # 텍스트가 없으면 함수 종료
        return

    AB.uploadAndStore(text)  # 추출된 텍스트를 개념:뜻, 문장:(핵심어튜플) 로 구성

    # 문제 유형 선택 창 열기
    D1.chooseQuiz(root)  # 문제 유형 선택 -> 이후 함수들은 모두 연결됨.

def main():
    # 메인 시작 화면 생성
    global root
    root = Tk()
    root.title("SKKU 퀴즈 - 시작")
    root.geometry("400x300")

    # 사용자 정의 폰트 설정
    custom_font = ('Arial', 12, 'bold')

    # 시작 버튼 안내 라벨
    start_label = Label(root, text="시작 버튼을 눌러 프로그램을 실행하세요.", font=custom_font)
    start_label.pack(pady=50)

    # 시작 버튼
    start_button = Button(
        root, text="시작", command=lambda: [root.withdraw(), start_program()], font=custom_font, width=20, height=2
    )  # root.withdraw()로 수정하여 메인 화면을 숨기고, 이후 프로그램이 종료되면 다시 첫 화면으로 돌아오게 만듦.
    start_button.pack(pady=20)

    root.mainloop()

main()
