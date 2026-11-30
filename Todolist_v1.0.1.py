import json                # 프로그램 시작 전 사전 작업
import os

def show_task_list():
    print(f"{DIM}ToDoList_v1.0.1{RESET}\n")
    if not tasks["tasks"]:               # 빈 리스트면 True
        print("No tasks available.")
    else:
        for count, task in enumerate(tasks["tasks"], start=1):
                if task["status"] == "done":
                    print(f" ✔  {count}. {STRIKE}{task['title']}{RESET}")
                else:
                    print(f" ㅁ {count}. {task['title']}")
                    
def clear_window():
    os.system("cls" if os.name == "nt" else "clear")

def reset():                #화면 리셋 함수
    clear_window()
    show_task_list()

def save():                    #저장 함수
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)

clear_window()

to_do = str
STRIKE = "\033[9m"
RESET = "\033[0m"
DIM = "\033[2m"

tasks = {"tasks": []}                    # tasks 딕셔너리 생성
FILE = "tasks_v1.0.json"

with open("guide.txt", "r", encoding="utf-8") as f:
    guide = f.read()

if not os.path.exists(FILE):              # 파일이 없으면
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f)               # 빈 리스트로 만들기
    clear_window()
    print(guide)
    exit_guide = input("\nsure to guide? (press Enter) :")
    reset()

with open(FILE, "r", encoding="utf-8") as f:
    tasks = json.load(f)                  # 파일 읽기

#----------------------------------

while True:                               #프로그램 시작

    show_task_list()
    if to_do == "d":
        print(f"\n{DIM}'{delete_tasks}' is deleted{RESET}")
    if to_do == "c":
        print(f"\n{DIM}'{check_tasks}' is changed{RESET}")
        
    
    if os.name =="nt":
        import msvcrt
        print("\nchoice : (a / d / c / e (exit) / g (guide) ) : ")
        to_do = msvcrt.getwch()
    else:
        to_do = input("\nchoice (a / d / c / exit / guide) : ")
    
    reset()

    match to_do:
    
        case "guide" | "g":
            clear_window()
            print(guide)
            exit_guide = input("\nsure to guide? (press Enter) :")
            reset()
            
        case "a":
            while True:
                add_tasks=input("\nadd tasks (exit : Enter) : ")
                if not add_tasks:
                    break
                tasks["tasks"].append({"title": add_tasks, "status" : "not done"})
                save()
                reset()

        case "d":
            while True:
                delete_tasks=input("\ndelete tasks : ")
                titles = [t["title"] for t in tasks["tasks"]]
                if delete_tasks in titles:
                    tasks["tasks"] = [t for t in tasks["tasks"] if t["title"] != delete_tasks]
                    save()
                    break
                else:
                    reset()
                    print(f"\nTask '{delete_tasks}' not found.")
                    
        case "c":
            while True:
                check_tasks=input("\nstatus change tasks : ")
                titles = [t["title"] for t in tasks["tasks"]]
                if check_tasks in titles:
                    for t in tasks["tasks"]:
                        if t["title"] == check_tasks:
                            t["status"] = "done" if t["status"] == "not done" else "not done"
                            save()
                            break
                else:
                    reset()
                    print(f"\nTask '{check_tasks}' not found.")
                    continue
                break
                   
                
        case "exit" | "e":
            reset()
            print("\n program ended.")
            break

    clear_window()



#---------------------------
# 패치노트
#---------------------------
# v1.0.0
#---------------------------
# 1. add, delete, change, exit 기능 구현
# 2. 항목이 외부 파일에 저장됨
# 3. 리스트가 항상 위에 떠 있음
# 4. 외부 저장 파일이 없을 새로 생성
# 5. 항목 완료 표시 기능 구현
#---------------------------
# v1.0.1 변경사항
#
# 1. add 모드를 연속하는 기능 추가
# 2. 변경사항 로그 추가
# 3. 제거 및 변경 모드에서 잘못 입력할 경우 다시 입력
# 4. 가이드 준비
# 5. 함수 추가로 코드 간략화
# 6. 모드 선택시 윈도우 환경에서 버튼으로 처리 가능
#---------------------------
# 다음 작업 
#---------------------------
# v1.0.2
#
# 1. 번호를 통해 체크나 삭제시 편리하게 변경
# 2. 가이드 작성 및 처음 사용자에게 가이드 표시
# 3. 전체삭제 옵션 추가
#---------------------------
# v1.1.x
#
# 1. 유저 세팅 만들기
# 2. 유저 세팅으로 딜리트와 애드 각각 모드 사용 여부 확인하기
# 3. 항목별 묶음 기능 만들기
