######################匯入模組######################
import pygame
import sys

######################初始化######################
pygame.init()  # 啟動pygame
clock = pygame.time.Clock()  # 建立時鐘物件
width = 640  # 設定視窗寬度
height = 320  # 設定視窗高度
######################建立視窗及物件######################
# 設定視窗大小
screen = pygame.display.set_mode((width, height))
# 設定視窗標題
pygame.display.set_caption("My Game")
######################建立畫布######################
# 建立畫布
bg = pygame.Surface((width, height))
# 畫布為白色(R, G, B)
bg_color = (162, 188, 224)
bg.fill(bg_color)

# 畫筆設定
brush_radius = 8
brush_color = (0, 0, 0)  # 左鍵畫筆顏色

# 紀錄滑鼠按鈕狀態
left_down = False
middle_down = False
right_down = False

######################繪製圖形######################
# 在 bg 畫布上繪製各種基本幾何圖形 (線、矩形、圓、橢圓、多邊形、弧)
# 這裡使用簡單常數與 pygame.draw，不使用 math 模組

# 直線 (單條與折線)
# pygame.draw.line(surface, color, start_pos, end_pos, width=1)
# - surface: 要繪製到哪個 Surface（通常是主畫面或一個畫布），這裡使用 bg
# - color: RGB 顏色三元組，範圍 0-255，例如 (0,0,0) 為黑色
# - start_pos: 起點座標 (x, y)
# - end_pos: 終點座標 (x, y)
# - width: 線寬（像素），預設為 1，若為 0 或未指定則視為 1
pygame.draw.line(bg, (0, 0, 0), (10, 10), (630, 10), 3)

# pygame.draw.lines(surface, color, closed, pointlist, width=1)
# - closed: 布林值，若為 True 會連接最後一個點回第一個點形成封閉多邊線
# - pointlist: 多個座標點的列表 [(x1,y1),(x2,y2),...]
# - width: 線寬
pygame.draw.lines(
    bg, (200, 40, 40), False, [(20, 30), (60, 60), (100, 30), (140, 60)], 3
)

# pygame.draw.aaline(surface, color, startpos, endpos, blend=1)
# - aaline 為抗鋸齒 (anti-aliased) 線，邊緣看起來較平滑
# - blend: 若為 1，會嘗試混合顏色以達到更佳抗鋸齒效果（視平台而定）
pygame.draw.aaline(bg, (0, 0, 150), (10, 300), (630, 300), 1)

# 矩形 (填滿與框線)
# pygame.draw.rect(surface, color, rect, width=0, border_radius=0)
# - rect: 四元組 (x, y, w, h)
#   * x, y: 矩形左上角座標
#   * w, h: 矩形寬度與高度
# - width: 線寬（預設 0 表示填滿矩形），若指定數字則只繪製邊框
# - border_radius: （pygame 2）圓角半徑，用來繪製圓角矩形（可選）
pygame.draw.rect(bg, (30, 150, 30), (10, 40, 120, 60))  # 填滿矩形
pygame.draw.rect(bg, (20, 20, 120), (140, 40, 120, 60), 4)  # 外框矩形（寬度=4）

# 圓形 (填滿與邊框)
# pygame.draw.circle(surface, color, center, radius, width=0)
# - center: 中心座標 (x, y)
# - radius: 半徑（像素）
# - width: 線寬，預設 0 為填滿；若指定正整數則繪製空心圓，數值為邊框寬度
pygame.draw.circle(bg, (220, 120, 0), (80, 200), 40)  # 填滿圓 (radius=40)
pygame.draw.circle(bg, (255, 220, 0), (220, 200), 30, 6)  # 空心圓 (radius=30, border=6)

# 橢圓
# pygame.draw.ellipse(surface, color, rect, width=0)
# - rect: 橢圓的 bounding rect (x, y, w, h)，橢圓會被限制在這個矩形內
# - width: 線寬，0 表示填滿
pygame.draw.ellipse(bg, (120, 0, 120), (260, 30, 120, 60))  # 填滿橢圓
pygame.draw.ellipse(bg, (0, 120, 200), (260, 110, 160, 80), 4)  # 橢圓外框 (width=4)

# 多邊形
# pygame.draw.polygon(surface, color, pointlist, width=0)
# - pointlist: 多邊形頂點列表，會自動將最後一個點連回第一個點來封閉多邊形
# - width: 線寬，0 表示填滿
pygame.draw.polygon(bg, (0, 200, 200), [(420, 160), (480, 60), (560, 160)])

# 弧 (使用數值常數模擬 pi，不使用 math 模組)
# pygame.draw.arc(surface, color, rect, start_angle, stop_angle, width=1)
# - rect: 定義弧線所屬的橢圓外框 (x, y, w, h)
# - start_angle 與 stop_angle: 以弧度 (radians) 表示角度，0 表示正右方，順時針為正方向
#   * 例如 0 到 pi/2 代表從右方到下方的四分之一圓弧
# - width: 線寬
pi = 3.14159265
pygame.draw.arc(bg, (200, 0, 200), (420, 30, 200, 120), 0, pi / 2, 4)

# 圓角矩形（pygame 2 支援 border_radius）
try:
    # border_radius: 設定為一個正整數，可將矩形的四個角變為圓角
    # 注意：舊版 pygame 的 draw.rect 可能不支援命名參數 border_radius
    pygame.draw.rect(bg, (180, 180, 180), (420, 210, 200, 80), border_radius=18)
except TypeError:
    # 若 pygame 版本不支援 border_radius，改畫普通矩形
    pygame.draw.rect(bg, (180, 180, 180), (420, 210, 200, 80))


######################循環偵測######################
while True:
    # fps = 60
    # 讓遊戲迴圈執行速度固定在每秒 60 次
    clock.tick(60)
    for event in pygame.event.get():
        # 使用者按關閉按鈕
        if event.type == pygame.QUIT:  # 如果按下[X]就退出
            sys.exit()  # 離開遊戲
        # 偵測滑鼠有沒有按下按鈕
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # 左鍵
                left_down = True
                print("滑鼠按下左鍵")
            if event.button == 2:  # 中鍵
                middle_down = True
                print("滑鼠按下中鍵")
            if event.button == 3:  # 右鍵
                right_down = True
                print("滑鼠按下右鍵")

        # 偵測滑鼠放開按鈕
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                left_down = False
            if event.button == 2:
                middle_down = False
            if event.button == 3:
                right_down = False

    # 讀取滑鼠座標
    mouse_x, mouse_y = pygame.mouse.get_pos()
    print(f"目前滑鼠座標:({mouse_x}, {mouse_y})")

    # 如果滑鼠左鍵按住 -> 當作畫筆在 bg 上繪製
    if left_down:
        pygame.draw.circle(bg, brush_color, (mouse_x, mouse_y), brush_radius)

    # 如果滑鼠右鍵按住 -> 當作橡皮擦，用 bg 的顏色畫圓蓋掉先前的內容
    if right_down:
        pygame.draw.circle(bg, bg_color, (mouse_x, mouse_y), brush_radius)

    # 繪製畫布於畫面左上角
    screen.blit(bg, (0, 0))
    # 更新視窗
    pygame.display.update()
