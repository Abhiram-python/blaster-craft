import pygame
from threading import *
from math import sin,cos,sqrt,acos
import random
from pygame import *

pygame.init()

win=pygame.display.set_mode((800,500))

pygame.display.set_caption("blaster craft")

pygame.display.set_icon(pygame.image.load("game_assets/blaster_craft_icon.ico"))

run=True

loby_show=True
selection_area_show=False

space_craft_1_coord=[-110,350]    
space_craft_2_coord=[900,50]

space_crafts_passed=False

space_craft_1_angle=-60
space_craft_2_angle=120

space_craft_represent_list=["game_assets/space_craft_1_represent.png","game_assets/space_craft_2_represent.png","game_assets/space_craft_3_represent.png","game_assets/space_craft_4_represent.png"]
space_crafts_list=["game_assets/space_craft_1.png","game_assets/space_craft_2.png","game_assets/space_craft_3.png","game_assets/space_craft_4.png"]
space_craft_show_loaction_list=[(360,170),(360,170),(360,170),(310,220)]
space_craft_scale_invers_ratio=[(209/215),1,1,(1/3)]
space_craft_play_x_width_list=[110,110,115,160]
space_craft_scale_x_list=[216,200,200,300]
space_craft_playing_cood=[(360,350),(360,350),(360,350),(340,400)]
space_craft_laser_list=["game_assets/red_laser.png","game_assets/blue_laser.png","game_assets/yellow_laser.png","game_assets/purple_laser.png"]

space_craft_show_index=int(open("game_assets/selected_craft.txt","r").read())


s_a_b_x1=0
s_a_b_y1=0

s_a_b_x2=0
s_a_b_y2=-500

laser_x=0
laser_y=0

game_starting_show=False
game_start_show=False

#####loaded images####

health_bar=pygame.image.load("game_assets/health_bar.png")
menu_bar=pygame.image.load("game_assets/menu_bar.png")
pause_bar=pygame.image.load("game_assets/resume_bar.png")
game_background=pygame.image.load("game_assets/selection_area_background.png")
s_c_represent_background=pygame.image.load("game_assets/s_c_represent_background.png")
play=pygame.image.load("game_assets/play.png")
select=pygame.image.load("game_assets/select.png")
selected=pygame.image.load("game_assets/selected.png")
back=pygame.image.load("game_assets/back.png")
astroid=pygame.image.load("game_assets/astroid.png")
enemy_craft=pygame.image.load("game_assets/enemy_craft.png")
enemy_laser=pygame.image.load("game_assets/enemy_laser.png")
control_big_circle=pygame.image.load("game_assets/control_big_circle.png")
control_big_circle.set_alpha(100)
blast=pygame.image.load("game_assets/blast.png")
craft_destroyed_bar=pygame.image.load("game_assets/craft_destroyed_bar.png")
high_score=pygame.image.load("game_assets/high_score.png")
score=pygame.image.load("game_assets/score.png")

#game starting variables

score_font=pygame.font.Font("pygame/freesansbold.ttf",15)
laser_move=False
s_c_represent_background_x=10
space_craft_represents_x=15
selected_or_not_x=650
back_x=10
play_x=665
playing_craft_x=360
playing_craft_y=170
health_bar_y=-30
menu_bar_y=-20
health_value_x=570
health_value_width=181
pause_true=False
space_craft_angle_right_move=False
space_craft_angle_left_move=False
laser_move_cood_change_update=True
astroid_cood_random_rand=True
astroid_y=-100
astroid_x=0
enemy_x=200
enemy_y=-100
enemy_x_random_rand=True
enemy_angle=0
enemy_laser_angle=0
enemy_player_line_slope=True
enemy_laser_x=0
enemy_laser_y=0
astroid_angle=0
circle_at_center=True
circle_at_mouse_location=False
enemy_laser_move_delay=0
enemy_blast=False
game_over_show=False
astroid_blast=False
score_value=0

def dis(x1,x2,y1,y2):
    dis_o=sqrt((x2-x1)*(x2-x1)+(y2-y1)*(y2-y1))
    return dis_o

##################loby##################

class loby:
    def __init__(self):
        global space_craft_1_coord,space_craft_2_coord
        global space_craft_1_angle,space_craft_2_angle
        global space_crafts_passed
        global loby_show,selection_area_show
        global space_craft_show_index

        loby_background=pygame.image.load("game_assets\\blue_space.jpg")

        win.blit(loby_background,(0,0))

        space_craft_1=pygame.image.load("game_assets\space_craft_2.png")
        space_craft_2=pygame.image.load("game_assets\space_craft_4.png")

        scaled_space_craft_1=pygame.transform.scale(space_craft_1,(90,90)) 
        scaled_space_craft_2=pygame.transform.scale(space_craft_2,(120,40))

        rotated_space_craft_1=pygame.transform.rotate(scaled_space_craft_1,space_craft_1_angle)
        rotated_space_craft_2=pygame.transform.rotate(scaled_space_craft_2,space_craft_2_angle)

        if space_craft_1_coord[0]>=810 and space_craft_1_coord[1]<=-110 and space_craft_2_coord[0]<=-120 and space_craft_2_coord[1]>=560:
            space_crafts_passed=True
        if space_craft_1_coord[0]<=-110 and space_craft_1_coord[1]>=350 and space_craft_2_coord[0]>=900 and space_craft_2_coord[1]<=50:
            space_crafts_passed=False

        if space_crafts_passed==False:
            space_craft_1_angle=-60
            space_craft_2_angle=120

            space_craft_1_coord[0]+=4
            space_craft_1_coord[1]-=2

            space_craft_2_coord[0]-=4
            space_craft_2_coord[1]+=2

        if space_crafts_passed==True:
            space_craft_1_angle=120
            space_craft_2_angle=300

            space_craft_1_coord[0]-=4
            space_craft_1_coord[1]+=2

            space_craft_2_coord[0]+=4
            space_craft_2_coord[1]-=2

        win.blit(rotated_space_craft_1,(space_craft_1_coord))
        win.blit(rotated_space_craft_2,(space_craft_2_coord))

        start=pygame.image.load("game_assets\start.png")
        win.blit(start,(300,220))

        win.blit(high_score,(300,10))

        high_score_value=open("game_assets/high_score.txt","r").read()

        win.blit(score_font.render(high_score_value,True,(0,0,0)),(410,21))

        mouse_location=pygame.mouse.get_pos()

        for x in range(300,508):
            for y in range(220,282):
                if mouse_location[0]==x and mouse_location[1]==y:
                    for event in pygame.event.get():
                        if event.type==pygame.MOUSEBUTTONDOWN:
                            loby_show=False
                            selection_area_show=True
                            space_craft_show_index=int(open("game_assets/selected_craft.txt","r").read())

                            
#######################selection_area#######################

class selection_area:
    def __init__(self):
        global loby_show,selection_area_show
        global space_craft_show_index
        global s_a_b_x1,s_a_b_x2,s_a_b_y1,s_a_b_y2
        global game_starting_show
        global space_craft_scale_x
        global playing_craft_x,playing_craft_y
        global event_type,run

        mouse_location=pygame.mouse.get_pos()

        s_a_b_y1+=0.5
        s_a_b_y2+=0.5

        if s_a_b_y1>=500:
            s_a_b_y1=-500
        if s_a_b_y2>=500:
            s_a_b_y2=-500

        #####game background#######

        win.blit(game_background,(s_a_b_x1,s_a_b_y1))


        win.blit(game_background,(s_a_b_x2,s_a_b_y2))

        #####space craft represent background#####

        s_c_represent_background.set_alpha(200)

        win.blit(s_c_represent_background,(10,40))
        
        ##########back blit###########

        win.blit(back,(10,5))

        ####################################
        
        #play blit

        win.blit(play,(665,8))

        # space_craft_represents_blit

        for i in range(len(space_craft_represent_list)):
            represent_image=pygame.image.load(space_craft_represent_list[i])
            win.blit(represent_image,(15,100*(i+1)))
        
        space_craft_image=pygame.image.load(space_crafts_list[space_craft_show_index])
        win.blit(space_craft_image,space_craft_show_loaction_list[space_craft_show_index])

        if space_craft_show_index==int(open("game_assets/selected_craft.txt","r").read()):
            win.blit(selected,(650,400))
        else:
            win.blit(select,(650,400))
        
        mouse_location=pygame.mouse.get_pos()

        for event in pygame.event.get():
            event_type=event.type

        ###play function###

        if mouse_location[0]>=665 and mouse_location[0]<=776 and mouse_location[1]>=8 and mouse_location[1]<=42:
            if event_type==pygame.MOUSEBUTTONDOWN:
                game_starting_show=True
                selection_area_show=False
                space_craft_scale_x=space_craft_scale_x_list[int(open("game_assets/selected_craft.txt","r").read())]
                playing_craft_x=space_craft_show_loaction_list[int(open("game_assets/selected_craft.txt","r").read())][0]
                playing_craft_y=space_craft_show_loaction_list[int(open("game_assets/selected_craft.txt","r").read())][1]

        ####black function###

        if mouse_location[0]>=10 and mouse_location[0]<=110 and mouse_location[1]>=5 and mouse_location[1]<=35:
            if event_type==pygame.MOUSEBUTTONDOWN:
                loby_show=True
                selection_area_show=False

        ###selection function###

        for x in range(650,761):
            for y in range(400,434):
                if mouse_location[0]==x and mouse_location[1]==y:
                    if event_type==pygame.MOUSEBUTTONDOWN:
                        open("game_assets/selected_craft.txt","w").write(str(space_craft_show_index))

        try:
            if event_type==pygame.QUIT:
                run=False
        except:
            pass

        class blit_function(Thread):
            def run(self):
                global space_craft_show_index

                #space craft selection input

                try:
                    if event_type==pygame.MOUSEBUTTONDOWN:
                        if mouse_location[0]>=15 and mouse_location[0]<=190:
                            for n in range(len(space_craft_represent_list)):
                                if mouse_location[1]>=100*(n+1) and mouse_location[1]<=180+(100*n):
                                    space_craft_show_index=n
                except:
                    pass
        blit_function().start()

class game_starting:
    def __init__(self):
        global s_a_b_x1,s_a_b_x2,s_a_b_y1,s_a_b_y2
        global game_starting_show
        global s_c_represent_background_x
        global space_craft_represents_x
        global selected_or_not_x
        global back_x,play_x
        global space_craft_scale_x,space_craft_scale_y
        global playing_craft_x,playing_craft_y
        global health_bar_y
        global menu_bar_y
        global health_value_x,health_value_width
        global game_start_show
        global laser_x,laser_y
        global space_craft_angle
        global laser_angle
        global astroid_cood_random_rand

        selected_craft_index=int(open("game_assets/selected_craft.txt","r").read())

        s_a_b_y1+=0.5
        s_a_b_y2+=0.5

        if s_a_b_y1>=500:
            s_a_b_y1=-500
        if s_a_b_y2>=500:
            s_a_b_y2=-500

        s_c_represent_background_x-=3
        space_craft_represents_x-=3
        selected_or_not_x+=3
        back_x-=3
        play_x+=3

        if int(health_bar_y)!=5:
            health_bar_y+=0.2
        if int(menu_bar_y)!=12:
            menu_bar_y+=0.2

        if playing_craft_y!=space_craft_playing_cood[selected_craft_index][1]:
            playing_craft_y+=2
        if playing_craft_x!=space_craft_playing_cood[selected_craft_index][0]:
            playing_craft_x+=1

        if int(space_craft_scale_x)!=space_craft_play_x_width_list[selected_craft_index]:
            space_craft_scale_x-=0.8
            space_craft_scale_y=space_craft_scale_x*space_craft_scale_invers_ratio[selected_craft_index]

        ###########background#########

        win.blit(game_background,(s_a_b_x1,s_a_b_y1))

        win.blit(game_background,(s_a_b_x2,s_a_b_y2))

        #####space craft represent background######

        win.blit(s_c_represent_background,(s_c_represent_background_x,40))

        ####back####

        win.blit(back,(back_x,5))

        ####play####

        win.blit(play,(play_x,8))


        for i in range(len(space_craft_represent_list)):
            represent_image=pygame.image.load(space_craft_represent_list[i])
            win.blit(represent_image,(space_craft_represents_x,100*(i+1))) 

        if space_craft_show_index==int(open("game_assets/selected_craft.txt","r").read()):
            win.blit(selected,(selected_or_not_x,400))
        else:
            win.blit(select,(selected_or_not_x,400))
        
        ######space craft#####

        space_craft_image=pygame.image.load(space_crafts_list[selected_craft_index])
        space_craft_scaled_image=pygame.transform.scale(space_craft_image,(space_craft_scale_x,space_craft_scale_y))
        win.blit(space_craft_scaled_image,(playing_craft_x,playing_craft_y))

        #########health bar#######

        win.blit(health_bar,(535,health_bar_y))

        if int(health_bar_y)==5:
            pygame.draw.rect(win,(0,255,0),pygame.Rect(health_value_x,16,health_value_width,2))

        ####menu bar####
        win.blit(menu_bar,(12,menu_bar_y))

        if playing_craft_y==space_craft_playing_cood[selected_craft_index][1] and int(health_bar_y)==5 and int(menu_bar_y)==12 and int(space_craft_scale_x)==space_craft_play_x_width_list[selected_craft_index]:
            game_starting_show=False
            game_start_show=True
            laser_x=playing_craft_x
            laser_y=playing_craft_y
            space_craft_angle=0
            laser_angle=0
            astroid_cood_random_rand=True

class game_start:
    def __init__(self):
        global pause_true
        global game_start_show
        global laser_x,laser_y
        global laser_move
        global space_craft_angle
        global space_craft_angle_right_move,space_craft_angle_left_move
        global laser_angle
        global run
        global health_value_width,health_value_x
        global event_type

        selected_craft_index=int(open("game_assets/selected_craft.txt","r").read())

        ####game background######
        win.blit(game_background,(s_a_b_x1,s_a_b_y1))

        win.blit(game_background,(s_a_b_x2,s_a_b_y2))

        mouse_location=pygame.mouse.get_pos()

        class all_function(Thread):
            def run(self):
                global s_a_b_x1,s_a_b_x2,s_a_b_y1,s_a_b_y2
                global space_craft_angle_left_move,space_craft_angle_right_move
                global space_craft_angle
                global laser_x,laser_y
                global laser_angle
                global rotated_laser
                global rotated_space_craft
                global rotated_laser,rotated_space_craft
                global laser_move_cood_change_update
                global laser_x_change,laser_y_change
                global laser_move
                global astroid_y,astroid_x
                global astroid_cood_random_rand
                global playing_craft_x,playing_craft_y
                global enemy_y,enemy_x
                global enemy_x,enemy_y,enemy_x_random_rand,enemy_angle
                global rotated_enemy
                global enemy_laser_angle,rotated_enemy_laser
                global enemy_player_line_slope
                global enemy_laser_x,enemy_laser_y
                global e_p_l_slope
                global line_equation_x,line_equation_y
                global astroid_angle,rotated_astroid
                global health_value_width,health_value_x
                global circle_at_mouse_location,circle_at_center
                global enemy_laser_move_delay
                global laser
                global game_start_show
                global enemy_blast
                global event_type
                global pause_true
                global game_over_show
                global astroid_blast
                global score_value
                
                enemy_y+=1.3

                astroid_y+=0.5

                s_a_b_y1+=0.5
                s_a_b_y2+=0.5

                if s_a_b_y1>=500:
                    s_a_b_y1=-500
                if s_a_b_y2>=500:
                    s_a_b_y2=-500

                #player function

                if health_value_width<=0:
                    health_value_width=0
                
                #laser_function

                if laser_move==True:

                    laser_y_change=10*cos(space_craft_angle*(3.14159265359/180))
                    laser_x_change=10*sin(space_craft_angle*(3.14159265359/180))
                    laser_angle=space_craft_angle

                    laser_y-=laser_y_change
                    laser_x-=laser_x_change
                    laser_move=False

                if laser_move==False:

                    if laser_x!=playing_craft_x or laser_y!=playing_craft_y:
                        laser_y-=laser_y_change
                        laser_x-=laser_x_change
                    else:
                        laser_angle=space_craft_angle

                if laser_y<-50 or laser_y>500 or laser_x<-50 or laser_x>1000:
                    laser_x=playing_craft_x
                    laser_y=playing_craft_y

                #enemy_function

                coso=(dis(playing_craft_x,enemy_x,0,0)/dis(playing_craft_x,enemy_x,playing_craft_y,enemy_y))

                if enemy_y<playing_craft_y:
                    angle_o=acos(coso)*(180/3.14159265359)
                if enemy_y>=playing_craft_y:
                    angle_o=-acos(coso)*(180/3.14159265359)

                if enemy_blast!=True:
                    if enemy_x<playing_craft_x:
                        enemy_angle=-(angle_o+90)
                    if enemy_x>playing_craft_x:
                        enemy_angle=angle_o+90

                if enemy_x_random_rand==True:
                    enemy_y=-600
                    enemy_x=random.randint(10,655)
                    enemy_laser_x=enemy_x
                    enemy_laser_y=enemy_y
                    enemy_laser_angle=enemy_angle
                    enemy_player_line_slope=True
                    enemy_blast=False
                    if enemy_x+enemy_craft.get_width()>320 and enemy_x+enemy_craft.get_width()<495 or enemy_x<495 and enemy_x>320:
                        pass
                    else:
                        enemy_x_random_rand=False

                if enemy_y>500:
                    enemy_x_random_rand=True

                if enemy_blast!=True:
                    if enemy_y>100:
                        if enemy_laser_move_delay>=100:
                            if enemy_player_line_slope==True:
                                e_p_l_slope=(enemy_y-playing_craft_y)/(enemy_x-playing_craft_x)
                                line_equation_y=enemy_y
                                line_equation_x=enemy_x
                                enemy_laser_angle=enemy_angle
                                enemy_player_line_slope=False
                                
                            if enemy_x>400:
                                enemy_laser_x-=3
                            if enemy_x<400:
                                enemy_laser_x+=3
                            
                            enemy_laser_y=e_p_l_slope*(enemy_laser_x-line_equation_x)+line_equation_y
                        else:
                            enemy_laser_move_delay+=1
                            enemy_laser_angle=enemy_angle
                            enemy_laser_x=enemy_x
                            enemy_laser_y=enemy_y
                    else:
                        enemy_laser_move_delay+=1
                        enemy_laser_angle=enemy_angle
                        enemy_laser_x=enemy_x
                        enemy_laser_y=enemy_y
                else:
                    enemy_laser_angle=enemy_angle
                    enemy_laser_x=enemy_x
                    enemy_laser_y=enemy_y

                #enemy laser and playing craft collision

                if enemy_laser_x+25>playing_craft_x and enemy_laser_x+25<playing_craft_x+space_craft_scale_x and enemy_laser_y+enemy_craft.get_height()-30>playing_craft_y and enemy_laser_y+enemy_craft.get_height()-30<playing_craft_y+space_craft_scale_y:
                    if health_value_width>0:
                        enemy_laser_x=enemy_x
                        enemy_laser_y=enemy_y
                        enemy_laser_move_delay=0
                        enemy_player_line_slope=True
                        health_value_width-=3
                        health_value_x+=3

                ######space craft and its things######

                laser=pygame.image.load(space_craft_laser_list[selected_craft_index])
                rotated_laser=pygame.transform.rotate(laser,laser_angle)

                space_craft=pygame.image.load(space_crafts_list[selected_craft_index])
                scaled_space_craft=pygame.transform.scale(space_craft,(space_craft_scale_x,space_craft_scale_y))
                rotated_space_craft=pygame.transform.rotate(scaled_space_craft,space_craft_angle)
                rotated_enemy=pygame.transform.rotate(enemy_craft,enemy_angle)
                rotated_enemy_laser=pygame.transform.rotate(enemy_laser,enemy_laser_angle)
                rotated_astroid=pygame.transform.rotate(astroid,astroid_angle)

                #laser ememy craft collide

                dis_laser_enemy_craft=dis(enemy_x,laser_x,enemy_y,laser_y)

                if enemy_blast==False:
                    if dis_laser_enemy_craft<50:
                        enemy_blast=True
                        laser_x=playing_craft_x
                        laser_y=playing_craft_y
                        laser_move=False
                        score_value+=1
                
                #astroid laser collision

                if laser_x+laser.get_width()-35>astroid_x and laser_x+laser.get_width()-35<astroid_x+astroid.get_width() and laser_y+45>astroid_y and laser_y+45<astroid_y+astroid.get_height():
                    astroid_blast=True
                elif laser_x+35>astroid_x and laser_x+35<astroid_x+astroid.get_width() and laser_y+45>astroid_y and laser_y+45<astroid_y+astroid.get_height():
                    astroid_blast=True

                # astroid_function

                if astroid_y>1500:
                    astroid_cood_random_rand=True

                if astroid_cood_random_rand==True:
                    astroid_x=random.randint(100,700)
                    astroid_y=-1000
                    astroid_angle=random.randint(0,180)
                    astroid_blast=False
                    astroid_cood_random_rand=False
                
                #astroid space craft colloid 

                if astroid_blast==False:
                    if astroid_x<=playing_craft_x+space_craft_scale_x-20 and astroid_x>=playing_craft_x or astroid_x+astroid.get_width()>=playing_craft_x+20 and astroid_x+astroid.get_width()<=playing_craft_x+space_craft_scale_x:
                        if astroid_y+astroid.get_height()>=playing_craft_y+30 and astroid_y+astroid.get_height()<=playing_craft_y+space_craft_scale_y:
                            game_over_show=True
                            game_start_show=False
                
                #controll circle and space craft angle

                if mouse_location[0]>=610 and mouse_location[0]<=610+180 and mouse_location[1]>=310 and mouse_location[1]<=310+179: 
                    circle_at_mouse_location=True
                    circle_at_center=False
                    cosf=(dis(0,0,382.5,mouse_location[1])/dis(683,mouse_location[0],382.5,mouse_location[1]))
                    angle_f=acos(cosf)*(180/3.14159265359)
                    if mouse_location[1]<382.5:
                        if mouse_location[0]<683:
                            space_craft_angle=angle_f
                        if mouse_location[0]>683:
                            space_craft_angle=-angle_f
                    elif mouse_location[1]==382.5:
                        if mouse_location[0]<683:
                            space_craft_angle=90
                        elif mouse_location[0]>683:
                            space_craft_angle=-90
                    else:
                        if mouse_location[0]<683:
                            space_craft_angle=180-angle_f
                        if mouse_location[0]>683:
                            space_craft_angle=angle_f-180
                else:
                    space_craft_angle=0
                    circle_at_center=True
                    circle_at_mouse_location=False
                
                #game over

                if health_value_width==0:
                    game_over_show=True
                    game_start_show=False

        ALL_FUNCTION=all_function()
        ALL_FUNCTION.start()

        try:
            win.blit(rotated_laser,(laser_x,laser_y))
            win.blit(rotated_space_craft,(playing_craft_x,playing_craft_y))
            win.blit(rotated_enemy_laser,(enemy_laser_x,enemy_laser_y))
            win.blit(rotated_enemy,(enemy_x,enemy_y))
            win.blit(rotated_astroid,(astroid_x,astroid_y))
            win.blit(control_big_circle,(610,310))
            if enemy_blast==True:
                win.blit(blast,(enemy_x,enemy_y))
            if astroid_blast==True:
                win.blit(blast,(astroid_x,astroid_y))
        except:
            pass

        ###health bar###
        win.blit(health_bar,(535,health_bar_y))

        pygame.draw.rect(win,(0,255,0),pygame.Rect(health_value_x,16,health_value_width,2))

        ####score bar
        win.blit(score,(40,5))

        win.blit(score_font.render(str(score_value),True,(0,0,0)),(111,13))

        #######menu bar#######

        win.blit(menu_bar,(12,menu_bar_y))

        ############control circle########
        
        if circle_at_center==True:
            pygame.draw.circle(win,(255,255,255),(683,382.5),20)
        if circle_at_mouse_location==True:
            pygame.draw.circle(win,(255,255,255),(mouse_location),20)

        ###laser move function###
        for event in pygame.event.get():
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_SPACE: 
                    laser_move=True
            elif event.type==pygame.MOUSEBUTTONDOWN:
                laser_move=True

            if event.type==pygame.KEYUP:
                if event.key==pygame.K_SPACE:
                    laser_move=False
            elif event.type==pygame.MOUSEBUTTONUP:
                laser_move=False

            if event.type==pygame.QUIT:
                run=False
                if int(open("game_assets/high_score.txt","r").read())<score_value:
                    open("game_assets/high_score.txt","w").write(str(score_value))

            ##menu bar function###
            if mouse_location[0]>=14 and mouse_location[0]<=35 and mouse_location[1]>=16 and mouse_location[1]<=33:
                if event.type==pygame.MOUSEBUTTONDOWN:
                    pause_true=True
                    game_start_show=False

class pause:
    def __init__(self):
        global pause_true
        global game_start_show
        global selection_area_show
        global s_c_represent_background_x
        global space_craft_represents_x
        global selected_or_not_x
        global back_x
        global play_x
        global playing_craft_x
        global playing_craft_y
        global health_bar_y
        global menu_bar_y
        global health_value_x
        global health_value_width
        global laser_move
        global space_craft_angle_left_move,space_craft_angle_right_move
        global laser_move_cood_change_update
        global astroid_cood_random_rand
        global astroid_x,astroid_y
        global enemy_x_random_rand
        global enemy_laser_x,enemy_laser_y
        global enemy_x,enemy_y
        global enemy_angle
        global enemy_laser_angle
        global enemy_player_line_slope
        global astroid_angle
        global enemy_laser_move_delay
        global enemy_blast
        global game_over_show
        global circle_at_center
        global circle_at_mouse_location
        global astroid_blast
        global score_value
        
        selected_craft_index=int(open("game_assets/selected_craft.txt","r").read())

        ####game background####

        win.blit(game_background,(s_a_b_x1,s_a_b_y1))

        win.blit(game_background,(s_a_b_x2,s_a_b_y2))

        ####health bar####

        win.blit(health_bar,(535,health_bar_y))

        pygame.draw.rect(win,(0,255,0),pygame.Rect(health_value_x,16,health_value_width,2))

        ###enemy_laser###

        win.blit(rotated_enemy_laser,(enemy_laser_x,enemy_laser_y))

        ###enemy_craft###

        win.blit(rotated_enemy,(enemy_x,enemy_y))

        ###laser###

        win.blit(rotated_laser,(laser_x,laser_y))

        ####score bar
        win.blit(score,(40,5))

        win.blit(score_font.render(str(score_value),True,(0,0,0)),(111,13))

        ####playing craft####

        playing_craft=pygame.image.load(space_crafts_list[selected_craft_index])
        scaled_playing_craft=pygame.transform.scale(playing_craft,(space_craft_scale_x,space_craft_scale_y))
        rotated_craft=pygame.transform.rotate(scaled_playing_craft,space_craft_angle)
        win.blit(rotated_craft,(playing_craft_x,playing_craft_y))

        ###controll circle###

        win.blit(control_big_circle,(610,310))

        if circle_at_center==True:
            pygame.draw.circle(win,(255,255,255),(683,382.5),20)
        if circle_at_mouse_location==True:
            pygame.draw.circle(win,(255,255,255),(mouse_location),20)

        ###pause bar###

        win.blit(pause_bar,(240,150))

        mouse_location=pygame.mouse.get_pos()

        if mouse_location[0]>=290 and mouse_location[0]<=379 and mouse_location[1]>=212 and mouse_location[1]<=239:
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    pause_true=False
                    game_start_show=True

        if mouse_location[0]>=450 and mouse_location[0]<=541 and mouse_location[1]>=212 and mouse_location[1]<=239:
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selection_area_show=True
                    pause_true=False
                    laser_move=False
                    s_c_represent_background_x=10
                    space_craft_represents_x=15
                    selected_or_not_x=650
                    back_x=10
                    play_x=665
                    playing_craft_x=360
                    playing_craft_y=170
                    health_bar_y=-30
                    menu_bar_y=-20
                    health_value_x=570
                    health_value_width=181
                    pause_true=False
                    space_craft_angle_right_move=False
                    space_craft_angle_left_move=False
                    laser_move_cood_change_update=True
                    astroid_cood_random_rand=True
                    astroid_y=-100
                    astroid_x=0
                    enemy_x=200
                    enemy_y=-100
                    enemy_x_random_rand=True
                    enemy_angle=0
                    enemy_laser_angle=0
                    enemy_player_line_slope=True
                    enemy_laser_x=0
                    enemy_laser_y=0
                    astroid_angle=0
                    circle_at_center=True
                    circle_at_mouse_location=False
                    enemy_laser_move_delay=0
                    enemy_blast=False
                    game_over_show=False
                    astroid_blast=False
                    if int(open("game_assets/high_score.txt","r").read())<score_value:
                        open("game_assets/high_score.txt","w").write(str(score_value))
                    score_value=0

class game_over:
    def __init__(self):
        global pause_true
        global game_start_show
        global selection_area_show
        global s_c_represent_background_x
        global space_craft_represents_x
        global selected_or_not_x
        global back_x
        global play_x
        global playing_craft_x
        global playing_craft_y
        global health_bar_y
        global menu_bar_y
        global health_value_x
        global health_value_width
        global laser_move
        global space_craft_angle_left_move,space_craft_angle_right_move
        global laser_move_cood_change_update
        global astroid_cood_random_rand
        global astroid_x,astroid_y
        global enemy_x_random_rand
        global enemy_laser_x,enemy_laser_y
        global enemy_x,enemy_y
        global enemy_angle
        global enemy_laser_angle
        global enemy_player_line_slope
        global astroid_angle
        global enemy_laser_move_delay
        global enemy_blast
        global game_over_show
        global circle_at_center
        global circle_at_mouse_location
        global game_starting_show
        global astroid_blast
        global score_value

        mouse_location=pygame.mouse.get_pos()

        selected_craft_index=int(open("game_assets/selected_craft.txt","r").read())

        ####game background####

        win.blit(game_background,(s_a_b_x1,s_a_b_y1))

        win.blit(game_background,(s_a_b_x2,s_a_b_y2))

        ####health bar####

        win.blit(health_bar,(535,health_bar_y))

        pygame.draw.rect(win,(0,255,0),pygame.Rect(health_value_x,16,health_value_width,2))

        ###enemy_laser###

        win.blit(rotated_enemy_laser,(enemy_laser_x,enemy_laser_y))

        ###enemy_craft###

        win.blit(rotated_enemy,(enemy_x,enemy_y))

        ###laser###

        win.blit(rotated_laser,(laser_x,laser_y))

        ####score bar
        win.blit(score,(40,5))

        win.blit(score_font.render(str(score_value),True,(0,0,0)),(111,13))

        ####playing craft####

        playing_craft=pygame.image.load(space_crafts_list[selected_craft_index])
        scaled_playing_craft=pygame.transform.scale(playing_craft,(space_craft_scale_x,space_craft_scale_y))
        rotated_craft=pygame.transform.rotate(scaled_playing_craft,space_craft_angle)
        win.blit(rotated_craft,(playing_craft_x,playing_craft_y))

        ###controll circle###
        
        win.blit(control_big_circle,(610,310))

        pygame.draw.circle(win,(255,255,255),(683,382.5),20)

        win.blit(rotated_astroid,(astroid_x,astroid_y))

        ####blast
        win.blit(blast,((playing_craft_x+(space_craft_scale_x)/2)-(blast.get_width())/2,(playing_craft_y+(space_craft_scale_y)/2)-(blast.get_height())/2))

        ####craft destroyed bar
        win.blit(craft_destroyed_bar,((240,150)))

        ##########replay
        if mouse_location[0]>=290 and mouse_location[0]<=379 and mouse_location[1]>=212 and mouse_location[1]<=239:
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    pause_true=False
                    game_starting_show=True
                    laser_move=False
                    s_c_represent_background_x=10
                    space_craft_represents_x=15
                    selected_or_not_x=650
                    back_x=10
                    play_x=665
                    playing_craft_x=360
                    playing_craft_y=170
                    health_bar_y=-30
                    menu_bar_y=-20
                    health_value_x=570
                    health_value_width=181
                    pause_true=False
                    space_craft_angle_right_move=False
                    space_craft_angle_left_move=False
                    laser_move_cood_change_update=True
                    astroid_cood_random_rand=True
                    astroid_y=-100
                    astroid_x=0
                    enemy_x=200
                    enemy_y=-100
                    enemy_x_random_rand=True
                    enemy_angle=0
                    enemy_laser_angle=0
                    enemy_player_line_slope=True
                    enemy_laser_x=0
                    enemy_laser_y=0
                    astroid_angle=0
                    circle_at_center=True
                    circle_at_mouse_location=False
                    enemy_laser_move_delay=0
                    enemy_blast=False
                    game_over_show=False
                    astroid_blast=False
                    if int(open("game_assets/high_score.txt","r").read())<score_value:
                        open("game_assets/high_score.txt","w").write(str(score_value))
                    score_value=0

        if mouse_location[0]>=450 and mouse_location[0]<=541 and mouse_location[1]>=212 and mouse_location[1]<=239:
            for event in pygame.event.get():
                if event.type==pygame.MOUSEBUTTONDOWN:
                    selection_area_show=True
                    pause_true=False
                    laser_move=False
                    s_c_represent_background_x=10
                    space_craft_represents_x=15
                    selected_or_not_x=650
                    back_x=10
                    play_x=665
                    playing_craft_x=360
                    playing_craft_y=170
                    health_bar_y=-30
                    menu_bar_y=-20
                    health_value_x=570
                    health_value_width=181
                    pause_true=False
                    space_craft_angle_right_move=False
                    space_craft_angle_left_move=False
                    laser_move_cood_change_update=True
                    astroid_cood_random_rand=True
                    astroid_y=-100
                    astroid_x=0
                    enemy_x=200
                    enemy_y=-100
                    enemy_x_random_rand=True
                    enemy_angle=0
                    enemy_laser_angle=0
                    enemy_player_line_slope=True
                    enemy_laser_x=0
                    enemy_laser_y=0
                    astroid_angle=0
                    circle_at_center=True
                    circle_at_mouse_location=False
                    enemy_laser_move_delay=0
                    enemy_blast=False
                    game_over_show=False
                    astroid_blast=False
                    if int(open("game_assets/high_score.txt","r").read())<score_value:
                        open("game_assets/high_score.txt","w").write(str(score_value))
                    score_value=0
                    
while run==True:

    if loby_show==True:
        loby()
    if selection_area_show==True:
        selection_area()
    if game_starting_show==True:
        game_starting()
    if game_start_show==True:
        game_start()
    if pause_true==True:
        pause()
    if game_over_show==True:
        game_over()

    pygame.display.update()

    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
