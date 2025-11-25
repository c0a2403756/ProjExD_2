import os
import sys
import pygame as pg
import random
import time


WIDTH, HEIGHT = 1100, 650
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]: #lec03 画面外判定
    """
    ・引数：kk_rct or bb_rct
    ・戻り値：判定結果（T or F）
    ・画面内ならT、画面外だとFを返す
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface) -> None: #ex01 ゲームオーバー画面
    """
    ・引数：screen
    ・戻り値：なし
    ・ゲームオーバー画面表示プログラムをまとめた関数
    """
    go_img = pg.Surface((WIDTH, HEIGHT))
    pg.draw.rect(go_img, (0, 0, 0), pg.Rect(0, 0, WIDTH, HEIGHT))
    font = pg.font.Font(None, 80)
    go_txt = font.render("Game Over", True, (255, 255, 255))
    go_img.blit(go_txt, [WIDTH/2-120, HEIGHT/2-40])
    gok_img = pg.image.load("fig/8.png")
    go_img.blit(gok_img, [WIDTH/2-200, HEIGHT/2-40])
    go_img.blit(gok_img, [WIDTH/2+200, HEIGHT/2-40])
    screen.blit(go_img, [0, 0])
    pg.display.update()
    time.sleep(5)


def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    ・引数：なし
    ・戻り値：爆弾の画像のリストと移動速度倍率のリストの、タプル
    ・爆弾のサイズ変更、移動速度変更プログラムの値を定義する関数
    """
    bb_imgs = []
    for r in range(1,9):
        bb_img = pg.Surface((20+10*r, 20+10*r))
        pg.draw.circle(bb_img, (255, 0, 0), (10+5*r, 10+5*r), 10+5*r)
        bb_img.set_colorkey((0, 0, 0))
        bb_imgs.append(bb_img)
    bb_accs = [1+x/2 for x in range(8)]
    return bb_imgs, bb_accs


def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    """
    ・引数：なし
    ・戻り値：キー→移動方向のタプル、値→画像データの辞書
    ・移動方向別のこうかとんの画像を定義する関数
    """
    kk_dict = {
        (0, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),
        (-5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9),
        (-5, 5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 45, 0.9),
        (0, 5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 90, 0.9),
        (5, 5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 135, 0.9),
        (5, 0): pg.transform.rotozoom(pg.image.load("fig/3.png"), 180, 0.9),
        (5, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 225, 0.9),
        (0, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 270, 0.9),
        (-5, -5): pg.transform.rotozoom(pg.image.load("fig/3.png"), 315, 0.9),
    }
    return kk_dict


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20,20)) #lec02 爆弾の定義
    pg.draw.circle(bb_img, (255, 0, 0), (10,10), 10)
    bb_img.set_colorkey((0, 0, 0))
    bb_rct = bb_img.get_rect()
    bb_rct.center = random.randint(0, WIDTH), random.randint(0, HEIGHT)
    vx = 5
    vy = 5
    bb_imgs = init_bb_imgs()[0]
    accs = init_bb_imgs()[1]
    kk_imgs=get_kk_imgs()

    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
            
        if kk_rct.colliderect(bb_rct): #lec04 ゲームオーバー設定
            print("game over")
            gameover(screen)
            return
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        DELTA = { #lec01 動作処理用辞書の作成
            pg.K_UP:(0, -5),
            pg.K_DOWN:(0, 5),
            pg.K_LEFT:(-5, 0),
            pg.K_RIGHT:(5, 0),
        }
        for key, mv in DELTA.items(): #DELTA内のキーと値をforで回す
            if key_lst[key]:
                sum_mv[0] += mv[0]
                sum_mv[1] += mv[1]
        # if key_lst[DELTA]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        kk_rct.move_ip(sum_mv)
        sum_mv_t = tuple(sum_mv)
        kk_img = kk_imgs[sum_mv_t]
        if check_bound(kk_rct) != (True, True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        screen.blit(kk_img, kk_rct)
        yoko, tate = check_bound(bb_rct)
        if not yoko:
            vx*=-1
        if not tate:
            vy*=-1
        vx_a = vx*accs[min(tmr//100,7)]
        vy_a = vy*accs[min(tmr//100,7)]
        bb_img = bb_imgs[min(tmr//100,7)]
        bb_rct.width = bb_img.get_rect().width
        bb_rct.height = bb_img.get_rect().height
        bb_rct.move_ip(vx_a, vy_a)
        screen.blit(bb_img, bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
