#모듈 역활 : 펫의 상태와 행동 관리
#화면,파일 처리외ㅏ 분리된 게임 규칙

class Pet:
    #클래스 역활 : 이름과 에너지를 가진 펫
    def __init__(self):
         #객체 생성 시 기본 상태 설정
        self.name="똥꼬"
        self.energy=50

    def rename(self, name): #새이름을 입력받아 바꾼 후, 성공여부를 return

        name = name.strip() #앞뒤 공백 제거

        if 1<= len(name) <= 12:
            self.name = name
            return True
        else:
            return False





    def feed(self):
        #밥 먹기 : 에너지 10 증가, 최대 100
        self.energy=min(100,self.energy+10)# 최소값 함수를 사용해 에너지가 100보다 커지지않게 설정

    def play(self):
        #놀기: 에너지 10 감소, 최소 0
        self.energy=max(0,self.energy-10)