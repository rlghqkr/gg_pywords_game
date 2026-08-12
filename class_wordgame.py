import random                
from pygame import mixer  

mixer.init()  # 사운드 믹서 초기화

# 클래스 정의
class WordGame:

    # 속성: words, count
    def __init__(self):
        self.words  = []
        self.count = 0

# 워드파일 로드 함수
    def wordLoad():
        words = []
        with open('data/word.txt', 'r', encoding='utf-8') as f:
            for line in f:
                word = line.strip()      
                if word:                 
                    words.append(word)
        return words


    # 워드게임 실행 함수
    def gameRun(words):

        count = 0             #맞춘 횟수 저장           
        quiz = random.sample(self.words, 5)   

                    
        for i in range(5):
            target = quiz[i]
            print(f'\n[{i + 1}/5] 다음 단어를 입력하세요: {target}')
            answer = input('입력 > ').strip()

            if answer == target:         
                print('정답입니다!')
                count += 1
                mixer.music.load('assets/good.wav')  
                mixer.music.play()
            else:
                print(f'틀렸습니다. 정답: {target}')
                mixer.music.load('assets/bad.wav')   
                mixer.music.play()

        
        return count

    # 점수결과 함수
    def scorePrint(count):
        
        print('\n===== 게임 결과 =====')
        print(f'맞춘 개수: {count} / 5')
        

        if count >= 3:                   
            print('합격입니다!')
        else:                            
            print('불합격입니다.')

    def run(self):
        words = self.wordLoad()
        count = self.gameRun()
        self.scorePrint()



# 프로그램 시작점
if __name__ == '__main__':
    wg = WordGame()
    wg.run()
