## 모듈 D4.서술형 한 문제씩 제시, 문제당 정답/오답 판단, 최종 채점 결과, 복습-종료버튼(D5로 이어짐) 

from tkinter import messagebox  # messagebox 추가 import
from tkinter import *
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from C import generateEssayQuiz
from D5 import reviewOrEnd
import AB  # keyConcept_dic을 가져오기 위해 AB 모듈 import

# 전역 변수 정의
incorrect_questions_essay = {}  # 오답 문제들을 저장할 딕셔너리

# 서술형 문제 버튼에 연결될 essay_quiz() 함수
def essay_quiz(root_param, chooseQuiz_screen):
    global root, essayQA_list, current_index, correct_answers, essayQuiz_screen

    # 초기 설정
    root = root_param
    current_index = 0
    correct_answers = 0
    essayQuiz_screen = None

    # keyConcept_dic을 AB 모듈에서 가져옴
    keyConcept_dic = AB.keyConcept_dic

    essayQA_list = generateEssayQuiz(keyConcept_dic)  # keyConcept_dic을 인자로 전달

    if not essayQA_list:
        # 문제가 생성되지 않은 경우 사용자에게 알림을 표시하고 함수 종료
        messagebox.showwarning("경고", "서술형 문제를 생성할 데이터가 없습니다.")
        return

    if chooseQuiz_screen:
        chooseQuiz_screen.withdraw()  # 문제 선택 창 숨기기

    # 첫 번째 서술형 문제 표시
    display_question()


# 서술형 문제를 표시하는 함수
def display_question():
    global essayQuiz_screen, entry

    # 이전 창을 파괴하고 새로운 창을 만듦
    if essayQuiz_screen:
        essayQuiz_screen.destroy()

    essayQuiz_screen = Toplevel(root)
    essayQuiz_screen.title("SKKU 퀴즈 - 서술형 문제")
    essayQuiz_screen.geometry("1000x400")

    item = essayQA_list[current_index]
    essayQuiz_label = Label(essayQuiz_screen, text=item[0], font=("Arial", 14))
    essayQuiz_label.pack(pady=50)

    entry = Entry(essayQuiz_screen, font=("Arial", 14), width=60, fg='gray')  # 사용자 입력을 위한 입력 칸 생성
    entry.insert(0, "빈칸에 들어갈 문장을 입력하세요.")
    entry.pack(pady=10)

    # 입력 칸을 클릭하면 기본 텍스트가 사라지도록 하는 함수
    def on_entry_click(event):
        if entry.get() == "빈칸에 들어갈 문장을 입력하세요.":
            entry.delete(0, "end")  # 기본 텍스트 삭제
            entry.config(fg='black')  # 텍스트 색을 검정으로 변경

    entry.bind("<FocusIn>", on_entry_click)  # 입력 칸 클릭 시 on_entry_click 함수 호출

    okButton = Button(essayQuiz_screen, text="확인", font=("Arial", 10), fg="black", bg="white", width=10, height=2,
                      command=check_answer)
    okButton.pack(pady=10)

# 다음 문제로 넘어가는 함수
def next_quiz():
    global current_index, essayQuiz_screen
    current_index += 1
    if current_index < len(essayQA_list):
        display_question()
    elif len(essayQA_list) > 0:
        # 모든 문제를 완료한 경우
        score = f"{correct_answers}/{len(essayQA_list)}"
        reviewOrEnd(root, score, incorrect_questions_essay=incorrect_questions_essay)  # 수정: root 인자를 추가하여 reviewOrEnd 함수 호출
        if essayQuiz_screen:
            essayQuiz_screen.destroy()  # 문제 풀이가 끝나면 창 닫기


# 사용자 답변을 평가하는 함수
def evaluate_answer(user_input, correct_answer):
    # TF-IDF 벡터화 후 코사인 유사도 계산
    vectorizer = TfidfVectorizer().fit_transform([user_input, correct_answer])
    vectors = vectorizer.toarray()
    cosine_sim = cosine_similarity([vectors[0]], [vectors[1]])[0][0]
    return cosine_sim


# 정답을 확인하는 함수
def check_answer():
    global correct_answers, incorrect_questions_essay

    user_input = entry.get()
    correct_answer = essayQA_list[current_index][1] if current_index < len(essayQA_list) else None
    similarity_score = evaluate_answer(user_input, correct_answer)

    # 채점 화면 생성
    mark_screen = Toplevel()
    mark_screen.title("SKKU 퀴즈 - 채점")
    mark_screen.geometry("1000x400")

    if similarity_score >= 0.7:  # 유사도가 70% 이상이면 정답으로 간주
        correct_answers += 1
        mark_label = Label(mark_screen, text="O", font=("Arial", 50, "bold"), fg="blue")
        result_label = Label(mark_screen, text="정답입니다", font=("Arial", 14), fg="blue")

        # 오답 목록에서 제거 (복습에서 제외)
        question = essayQA_list[current_index][0]
        if question in incorrect_questions_essay:
            del incorrect_questions_essay[question]
    else:
        mark_label = Label(mark_screen, text="X", font=("Arial", 50, "bold"), fg="red")
        result_label = Label(mark_screen, text="오답입니다", font=("Arial", 14), fg="red")
        question = essayQA_list[current_index][0]  # 서술형 문제
        incorrect_questions_essay[question] = correct_answer  # 문제를 key로 정답을 값으로 저장

    mark_label.pack(pady=15)
    result_label.pack(pady=10)

    next_button = Button(mark_screen, text="다음 문제", font=("Arial", 12), fg="black", bg="white", width=10, height=2,
                         command=lambda: [mark_screen.destroy(), next_quiz()])
    next_button.pack(pady=20)


# 복습 버튼 클릭 시 오답 문제 복습
def review_essay(root):
    global incorrect_questions_essay, essayQA_list, current_index, correct_answers, essayQuiz_screen

    if not incorrect_questions_essay:
        messagebox.showinfo("복습 없음", "복습할 오답이 없습니다!")
    else:
        # 오답 문제들만 다시 복습 리스트로 설정
        essayQA_list = list(incorrect_questions_essay.items())  # 오답 문제 (질문, 정답) 튜플 형태로 리스트에 추가
        incorrect_questions_essay.clear()  # 오답 리스트 초기화
        current_index = 0
        correct_answers = 0

        if essayQuiz_screen:
            essayQuiz_screen.destroy()  # 기존 창 닫기

        # 첫 번째 오답 문제 표시
        display_question()


