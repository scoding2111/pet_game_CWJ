#모듈 역활 : 펫의 상태를 JSON 파일에 저장, 복원
import json #딕셔너리와 JSON 파일 변환
from.paths import SAVE_PATH # .paths(.=같은 패키지 paths=paths.py)

def save_pet(pet):
    #입력: 펫 펫객체(오브젝트)/객체의 name과 energy를 파일에 dict로 기록
    data = {"name":pet.name,"energy":pet.energy}

    #w:기존 내용 교체/with:작업후 파일 자동으로 close()를 해줌
    with open(SAVE_PATH,"w",encoding="utf-8")as file:
        #dump(가져올 데이터 / 기록할 파일/ 힌글 유지)
        json.dump(data,file,ensure_ascii=False)

def load_pet(pet):
    #입력:펫 객체/결과: 저장값으로 기존 객체 갱신
    #r:읽기

    with open(SAVE_PATH,"r",encoding="utf-8") as file:
        data = json.load(file) # load:JSON을 파이썬 데이터로 변환





    #자료형과 데이터 값을 검사후 문제가 있으면 강제로 error발생(raise)
    #누군가 json 파일을 마음대로 수정했는지 검사하는 작업
    if type(data) != dict:
        raise ValueError("저장 형식 오류")

    name=data.get("name") # 키가 없으면 None
    energy=data.get("energy")

    if type(name) != str or type(energy) != int:
        raise ValueError("저장값 종류 오류")
    if not 0 <= energy <= 100:
        raise ValueError("에너지 범위 오류")



    #이름 검사, 반영 후 에너지 복원
    if not pet.rename(name):
        raise ValueError("이름 길이 오류")
        
    #위쪽에서 error가 raise되지 않았다면
    #현제 오브젝트의 pet.name과 pet.energy를 json 파일안에 있던 값으로 바꾼다 (불러오기)
    pet.name=name
    pet.energy = energy
    