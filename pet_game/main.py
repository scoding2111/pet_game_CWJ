#파일 역활 : 창 생성, 버튼 입력, 상태 표시
import tkinter as tk #창,입력창,버튼 구성
from pet_pack.character import Pet #펫 클래스
from pet_pack.paths import IMAGE_PATH #이미지 절대 경로
from pet_pack.storage import save_pet, load_pet #저장,복원 함수

#캐릭터와 창 생성
pet =Pet()
window=tk.Tk()
window.geometry("360x490")

#PhotoImage: PNG 읽기
picture = tk.PhotoImage(master=window,file=IMAGE_PATH)
tk.Label(window,image=picture).pack(pady=10)
status=tk.Label(window,font=("",14)) # save.json에 기록된 데이터를 가져와서 표시할 label
status.pack(pady=5)

name_label = tk.Label(window,text="펫 이름 (1~12자)")
name_label.pack()

#Entry : 입력칸
name_entry = tk.Entry(window,width=20)
name_entry.insert(0,pet.name) #insert:기본값입력
name_entry.pack(pady=3)

notice=tk.Label(window,text="이름 입력 후 이름 변경 선택")
notice.pack(pady=5)

def refresh():
    #현재 상태를 이름표와 창 제목에 표시
    status.config(text=f"{pet.name} ㅣ 에너지 {pet.energy}")
    window.title(f"{pet.name} 돌보기")

def rename():
    #get:입력값 읽기/rename:검사 후 이름 변경
    if pet.rename(name_entry.get()):
        name_entry.delete(0,tk.END) #입력창 전체 지우기
        name_entry.insert(0,pet.name) #정리된 이름 표시
        refresh()
        notice.config(text="이름변경완료:저장 버튼으로 기록")
    else:
        notice.config(text="앞뒤 공백 제외 1~12자 입력")

def feed():
    #밥 먹기 처리 후 화면 갱신
    pet.feed()
    refresh()
    notice.config(text="밥 먹기 완료")

def play():
    #놀기 처리 후 화면 갱신
    pet.play()
    refresh()
    notice.config(text="놀기완료")

def save():
    #현재 이름,에너지 저장/파일 오류 안내
    try:
        save_pet(pet)
        notice.config(text="저장 완료")
    except OSError:
        notice.config(text="저장 실패:폴더 권한 확인")

def load():
    #저장값 복원 후 이름 입력창,화면 동기화
    try:
        load_pet(pet)
        name_entry.delete(0,tk.END)
        name_entry.insert(0,pet.name)
        refresh()
        notice.config(text="불러오기 완료")
    except FileNotFoundError:
        notice.config(text="저장 파일 없음:먼저 저장")
    except (OSError,ValueError):
        notice.config(text="불러오기 실패:저장 파일 확인")

def decrease_energy():
    #에너지 1감소, 최소 0
    pet.energy=max(0,pet.energy-1)
    #화면 갱신
    refresh()
    #1000ms(1초)뒤 다시 실행
    window.after(1000,decrease_energy)



#command:함수 이름 전달/클릭시 함수 호출
tk.Button(window,text="이름 변경",command=rename,width=20).pack(pady=2)
tk.Button(window,text="밥 주기",command=feed,width=20).pack(pady=2)
tk.Button(window,text="놀기",command=play,width=20).pack(pady=2)
tk.Button(window,text="저장",command=save,width=20).pack(pady=2)
tk.Button(window,text="불러오기",command=load,width=20).pack(pady=2)



refresh() #최초 상태 표시
window.after(5000,decrease_energy)
window.mainloop() #창의 클릭,입력 이벤트 처리
