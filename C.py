## 모듈 C. 추출한 개념:뜻, 핵심어를 바탕으로 유형별로 문제와 답 생성 

from tkinter import messagebox
import random
import re
import AB  # AB 모듈에서 keyConcept_dic을 가져오기 위해 import

# OX 채점 함수
def checkAnswer_ox(concept, meaning):
    correctAnswer = AB.keyConcept_dic.get(concept)  # 기존 딕셔너리에서 개념에 대응되는 뜻을 정답으로 받아오기
    if correctAnswer == meaning:
        return "O"
    else:
        return "X"

# OX 문제 생성 함수
def generate_ox_quiz(keyConcept_dic):
    if not keyConcept_dic:
        messagebox.showwarning("경고", "OX 문제를 생성할 데이터가 없습니다.")
        return []

    onlyConcept_list = list(keyConcept_dic.keys())
    onlyMeaning_list = list(keyConcept_dic.values())

    random.shuffle(onlyConcept_list)
    random.shuffle(onlyMeaning_list)
    oxQA_list = []

    for i in range(len(onlyConcept_list)):
        randomConcept = onlyConcept_list[i]
        randomMeaning = onlyMeaning_list[i]
        result = checkAnswer_ox(randomConcept, randomMeaning)

        endverb = None

        # '이다'가 포함된 경우 50% 확률로 '이/가 아니다'로 변경
        if randomMeaning.endswith("이다."):
            if random.choice([True, False]):  # 50% 확률
                endverb = "이/가 아니다."
                question = f"{randomConcept}은/는 {randomMeaning[:-4]}{endverb}"
            else:
                question = f"{randomConcept}은/는 {randomMeaning}"
        else:
            question = f"{randomConcept}은/는 {randomMeaning}"

        # '이/가 아니다'로 변환되었을 경우 정답을 반전
        if endverb == "이/가 아니다." and result == "O":
            result = "X"
        elif endverb == "이/가 아니다." and result == "X":
            result = "O"

        oxQA_list.append((question, result))

    return oxQA_list

# 빈칸 문제 생성 함수 수정: 두 개의 매개변수를 받도록 수정
def generateBlankQuiz(keyWord_dic, keyConcept_dic):
    if not keyWord_dic:
        messagebox.showwarning("경고", "빈칸 문제를 생성할 데이터가 없습니다.")
        return []

    blankQA_list = []

    for sentence, keywords in keyWord_dic.items():
        # 문장에서 키워드들을 찾는다
        blanks = [keyword for keyword in keywords if keyword in sentence]
        
        # 타겟 단어가 여러 개 있을 경우 하나만 랜덤하게 선택
        if len(blanks) > 1:
            blank_to_remove = random.choice(blanks)
        elif len(blanks) == 1:
            blank_to_remove = blanks[0]
        else:
            continue  # 타겟 단어가 없을 경우 다음으로 넘어감
        
        # 선택된 단어를 빈칸으로 변경
        modified_sentence = re.sub(fr"\b{re.escape(blank_to_remove)}\b", "____", sentence, count=1)
        blankQA_list.append((modified_sentence, blank_to_remove))

    random.shuffle(blankQA_list)
    return blankQA_list

# keyWord_dic과 keyConcept_dic 예시
target_words = {
    "문자열 자료형 : 문자, 단어 등으로 구성된 문자들의 '집합', '따옴표'를 사용하여 정의한다.": ["집합", "따옴표"]
}
keyConcept_dic = {}  # 필요에 따라 채울 수 있음

# 빈칸 문제 생성
blankQA_list = generateBlankQuiz(target_words, keyConcept_dic)

# 서술형 문제 생성 함수
def generateEssayQuiz(keyConcept_dic):
    if not keyConcept_dic:
        messagebox.showwarning("경고", "서술형 문제를 생성할 데이터가 없습니다.")
        return []

    essay_quiz_list = []

    for concept, meaning in keyConcept_dic.items():
        modifyConcept = (f"{concept}은/는 _______이다.", meaning)
        essay_quiz_list.append(modifyConcept)

    random.shuffle(essay_quiz_list)
    return essay_quiz_list

