import json                # 프로그램 시작 전 사전 작업
import os


to_do = str
STRIKE = "\033[9m"
RESET = "\033[0m"
DIM = "\033[2m"


settings = "user_setting_v1.0.json"
FILE = "tasks_v1.0.json"


def clear_window():
    os.system("cls" if os.name == "nt" else "clear")
    print("\033[3J", end="", flush=True)          # 스크롤백까지 지우기


if not os.path.exists(FILE):              # 파일이 없으면
    tasks = {"tasks": []}
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f)               # 빈 리스트로 만들기
    clear_window()
    print(guide)                          # 처음용자에게 가이드 표시
    exit_guide = input("\nsure to guide? (press Enter) :")
    clear_window()
    
if not os.path.exists(settings)             #generate user setting file
    

with open(FILE, "r", encoding="utf-8") as f:     #파일 불러오기
    tasks = json.load(f) 

with open("guide.txt", "r", encoding="utf-8") as f:
    guide = f.read()
    

def show_task_list():
    global numbering
    numbering = 1
    print(f"{DIM}ToDoList_v1.0.2{RESET}\n")
    if not tasks["tasks"]:                       # 빈 리스트면 True
        print("\033[2;3mNo tasks available.\033[0m")
    else:
        for count, task in enumerate(tasks["tasks"], start=1):
            numbering = count + 1
            task["number"] = count
            if task["status"] == "done":
                print(f" ✔  {count}. {STRIKE}{task['title']}{RESET}")
            else:
                print(f" ㅁ {count}. {task['title']}")
            
        save()
                
    return numbering
    
    
def reset():                                    #화면 리셋 함수
    clear_window()
    show_task_list()


def save():                    #저장 함수
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


reset()


#----------------------------------

while True:                               #프로그램 시작

    if to_do == "d":
        print(f"\n{DIM}'{delete}' was deleted{RESET}" if delete_tasks != "EXIT" else f"\n{DIM}exit delete mode{RESET}")
    if to_do == "c":
        print(f"\n{DIM}'{check}' was changed{RESET}" if check_tasks != "EXIT" else f"\n{DIM}exit check mode{RESET}")
        
    
    if os.name =="nt":
        import msvcrt
        print("\nchoice ( a/d/c/e(exit, Esc) /g(guide), delete all )\n>> ")
        to_do = msvcrt.getwch()
    else:
        to_do = input("\nchoice ( a/d/c/e(exit) /g(guide), delete all(x) )\n>> ")
    
    reset()


    match to_do:
    
        case "guide" | "g" | "G" | "GUIDE":
            clear_window()
            print(guide)
            exit_guide = input("\nsure to guide? (press Enter) :")
            clear_window()
            
        case "add" | "a" | "A" | "ADD":
            while True:
                add_tasks=input("\nadd tasks (exit : Enter) : ")
                if not add_tasks:
                    break
                tasks["tasks"].append({"number" : numbering, "title": add_tasks, "status" : "not done"})
                save()
                reset()

        case "delete" | "d" | "D" | "DELETE":
            while True:
                delete_tasks=input("\ndelete tasks (exit : EXIT) : ")
                number = [t["number"] for t in tasks["tasks"]]
                titles = [t["title"] for t in tasks["tasks"]]
                try:
                    delete_tasks = int(delete_tasks)
                    if delete_tasks in number:
                        deleting = int(int(delete_tasks) - 1)
                        delete = tasks["tasks"][deleting]["title"]
                        tasks["tasks"] = [t for t in tasks["tasks"] if t["number"] != delete_tasks]
                        save()
                        break
                    else:
                        reset()
                        print(f"\n\033[3mNumber '{delete_tasks}' is not found.\033[0m")
                        continue
                except ValueError:
                    if delete_tasks == "EXIT" :
                        break
                    elif delete_tasks in titles :
                        delete = delete_tasks
                        tasks["tasks"] = [t for t in tasks["tasks"] if t["title"] != delete_tasks]
                        save()
                        break
                    else:
                        reset()
                        print(f"\n\033[3m'{delete_tasks}' is not found.\033[0m")
                        continue
                    
        case "change" | "c" | "check" | "C" | "CHANGE" | "CHECK" :
            while True:
                check_tasks=input("\nstatus change tasks (exit : EXIT): ")
                number = [t["number"] for t in tasks["tasks"]]
                titles = [t["title"] for t in tasks["tasks"]]
                try:
                    check_tasks = int(check_tasks)
                    if check_tasks in number:
                        for t in tasks["tasks"]:
                            if t["number"] == check_tasks:
                                t["status"] = "done" if t["status"] == "not done" else "not done"
                                checking = check_tasks -1
                                check = tasks["tasks"][checking]["title"]
                                save()
                                break
                    else:
                        reset()
                        print(f"\n\033[3mNumber '{check_tasks}' is not found.\033[0m")
                        continue
                            
                except ValueError:    
                    if check_tasks == "EXIT":
                        break
                    elif check_tasks in titles :
                        for t in tasks["tasks"]:
                            if t["title"] == check_tasks:
                                t["status"] = "done" if t["status"] == "not done" else "not done"
                                check = check_tasks
                                save()
                                break
                        
                    else:
                        reset()
                        print(f"\n\033[3mTask '{check_tasks}' is not found.\033[0m")
                        continue
                break
                   
                
        case "E" | "exit" | "e" | "\x1b" | "EXIT":
            print(f"\n  {DIM}program ended.{RESET}")
            break

        case "delete all" | "x" | "X":
            sure = input("\nAre you sure to delete all? (y/n)\n>> ")
            if sure == "y":
                reset()
                tasks = {"tasks": []}
                save()
                print("\nAll tasks deleted. (press Enter)")
                input(">> ")
            else:
                continue
                
            
    reset()



#---------------------------
# 패치노트
#---------------------------
# v1.0.0
#---------------------------
# 1. add, delete, change, exit 기능 구현
# 2. 항목이 외부 파일에 저장됨
# 3. 리스트가 항상 위에 떠 있음
# 4. 외부 저장 파일이 없을 시 새로 생성
# 5. 항목 완료 표시 기능 구현 (change 체크 표시)
#---------------------------
# v1.0.1 변경사항
#
# 1. add 모드를 연속하는 기능 추가
# 2. 변경사항 로그 추가
# 3. 제거 및 변경 모드에서 잘못 입력할 경우 다시 입력
# 4. 가이드 추가
# 5. 함수 추가로 코드 간략화
# 6. 모드 선택시 윈도우 환경에서 버튼으로 처리 가능
# 7. 깃허브 업로드, 설명 글 작성
#---------------------------
# v1.0.2 변경사항
#
# 1. 번호를 통해 체크나 삭제시 편리하게 변경
# 2. 전체삭제 옵션 추가
# 3. json 파일 구조 변경 - 기존 사용하던 파일을 사용해도 되나,
#    기존 버전에서 만든 항목은 구버전과 동일하게 이름을 입력하여 제거, 변경해야함
#---------------------------
# 다음 작업
#---------------------------
# v1.1.x
#
# 1. 유저 세팅 만들기
# 2. 유저 세팅으로 딜리트와 애드 각각 모드 사용 여부 확인하기
# 3. 항목별 묶음 기능 만들기