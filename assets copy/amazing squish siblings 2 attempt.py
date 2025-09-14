import pygame
import time
import random
pygame.mixer.init()
pygame.font.init()
#setting variables
width,height = 960,720
window = pygame.display.set_mode((width,height))
pygame.display.set_caption("Amazing Squish Siblings 2")

title = pygame.transform.scale(pygame.image.load("realrealtitlescreen.png"),(width,height))
title2 = pygame.transform.scale(pygame.image.load("characterscreen.svg"),(width,height))


charactericons = ["testselect-2.svg","bhkselect.svg","bidenselect.svg","trumpselect.svg","obamaselect.svg","luxselect.svg",
"ratselect.svg","blakeselect.svg","invictusselect.svg"]
characters = ["Test_2","Buff Hello Kitty","Joe Biden","Donald Trump","Barack Obama","Luxintrus","Rat","Blake","Diansu"]

pygame.mixer.music.load("asslobbymsuic.ogg")

parryflash = pygame.Surface((width,height))
parryflash.fill((255,255,255))
parryfade=100
parryflash.set_alpha(100)

particles = []
particlesprites = []

gamestart = 0

#debuffs
debuffparticles = {"ink":8,"greenflame":9}
p1debuffs = []
p1debufft = []
p2debuffs = []
p2debufft = []

pwid,phig = 60, 60
px,py=width/3,height/3
p2x,p2y=(width/3)*2,height/3

# 1 = dash
# 2 = super hit
# 3 = shoot
# 4 = launch
# 5 = heal
# 6 = pound
# 7 = spin
# 8 = charge hit
# 9 = teleport
# 10 = pull
# 11 = up then slam (funny pyra & kirby up b)
# 12 = charge shoot
# 13 = vampire hit
# 14 = % increase for everyone
# 15 = bom
# 16 = summon minion
# 17 = swap
# 18 = diagonal dash
# 19 = green fire

#add BEFORE last value
sspecs=[1,2,3,13,1,10,7,1,19,1]
sspecsdmg=[30,50,30,30,30,-30,50,30,5,30]
uspecs=[4,11,4,5,15,6,16,11,18,18]
uspecsdmg=[15,60,15,0,40,60,20,61,0,15]
nspecs=[7,8,12,14,12,16,17,10,8,17]
nspecsdmg=[50,1,0.8,10,0.8,10,0,-30,1.2,0]


p1id = random.randint(0,len(characters)-1)
p2id = random.randint(0,len(characters)-1)

thing = pygame.transform.scale(pygame.image.load("meadowhitbox.svg"),(width,height))
thing.set_colorkey((255,255,255))
#thing = pygame.image.load("meadow.svg")
visual1 = pygame.transform.scale(pygame.image.load("meadowvisual.svg"),(width,height))
thingbox = thing.get_rect()
thingmask = pygame.mask.from_surface(thing)
maskimg = thingmask.to_surface()

testimg = pygame.image.load("realtestspritesheet.png").convert_alpha()

sprites= ["realtestspritesheet.png","buffhkspritesheet.png","bidensheet.png","trumpsheet.png","obamasheet.png",
"luxsheet.png","ratsheet.png","winsheet.png","realinvictussheet.png","inkratsheet.png"]
minionsprites= ["blotsheet.png","rodentsheet.png"]
particleimg= ["hit.svg","parryhit.svg","heal.svg","realhit.svg","bidenbeam.svg","bidenbeam2.svg","explosion.svg",
"explosion2.svg","inkblot.svg","greenflame.svg"]

p1sprite = pygame.image.load(sprites[p1id])
p2sprite = pygame.image.load(sprites[p2id])

font = pygame.font.SysFont("monospace",50)

def particle(x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange,flip=0):
	particles.append([x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange,flip])
	particlesprites.append(particleimg[typ])
particle(100,100,0,0,0,90,0,0.5,0,20,0,50,0,3)

def processparticles(particle_lis):
	for i in range(len(particles)):
		try:
			particle_list=particles
			particles[i][0]+=particle_list[i][3]
			particles[i][1]+=particle_list[i][4]
			particles[i][3]=particle_list[i][3]*(1-particle_list[i][10])
			particles[i][4]=particle_list[i][4]*(1-particle_list[i][10])
			particles[i][1]+=particle_list[i][6]
			particles[i][8]+=particle_list[i][9]
			particles[i][7]+=particle_list[i][12]
			particles[i][5]+=particle_list[i][13]
		
			particles[i][11] -= 1
			if particles[i][11] < 1:
				del(particlesprites[i])
				del(particles[i])
		except:
			break
		#return particle_list

#specials
# 1 = dash
# 2 = super hit
# 3 = shoot
# 4 = launch
# 5 = heal
# 6 = pound
# 7 = spin
# 8 = charge hit
# 9 = teleport
# 10 = pull
# 11 = up then slam (funny pyra & kirby up b)
# 12 = charge shoot
# 13 = vampire hit
# 14 = both % up by 30
# 15 = up + bom
# 16 = summon minion
# 17 = swap
# 18 = diagonal up
# 19 = fire

hitxoffsets = [100,70,1000,0,0,0,50,70,100,100,20,1000,70,0,20,0,0,0,100]
hityoffsets = [(-20),(-20),0,0,0,0,(-20),(-20),(-20),(-20),(0),0,(-20),0,0,0,0,0,(-20)]

def special(plrx, plry, othrx, othry, typ, dmg, dirc, plr, perc,parry):
	global p1id
	global p2id
	global playerframes
	global player2frames
	global playerdir
	global player2dir
	hit = False
	if plr == 1:
		shid = p1id
	else:
		shid = p2id
	poundbox=0
	kbx=0
	kby=0
	if typ == 0:
		specboxmask=pygame.mask.Mask((0,0))
	elif typ == 2 or typ == 8 or typ == 13:
		specboxmask=pygame.mask.Mask((180,80))
	elif typ == 3 or typ ==12:
		specboxmask=pygame.mask.Mask((2000,40))
		if dirc:
			shdir = 0
		else:
			shdir = 180
			
		if typ == 3:
			shootparticle(plrx,plry,shdir,shid,charge=False)
		else:
			shootparticle(plrx,plry,shdir,shid,charge=True)
	elif typ == 19:
		specboxmask=pygame.mask.Mask((220,80))
		for i in range(random.randint(10,20)):
			if not dirc:
				particle(plrx+20,plry+poundbox,9,random.randint(14,40),random.randint(-3,3),0,0,random.randint(1,2),0,random.randint(8,14),0,random.randint(10,20),0,0)
			else:
				particle(plrx+20,plry+poundbox,9,random.randint(-40,-14),random.randint(-3,3),0,0,random.randint(1,2),0,random.randint(8,14),0,random.randint(10,20),0,0)
		if plr == 1:
			p2debuffs.append("greenflame")
			p2debufft.append(120)
		else:
			p1debuffs.append("greenflame")
			p1debufft.append(120)
	elif typ == 4 or typ == 5 or typ == 14 or typ == 16 or typ == 17 or typ == 18:
		specboxmask=pygame.mask.Mask((0,0))
	elif typ == 6 or typ == 11 or typ == 15:
		poundbox=0
		specboxmask=pygame.mask.Mask((80,40+(poundbox)))
		if plr==1:
			while not thingmask.overlap(playermask,((plrx+hitxoffsets[typ-1]),(plry+poundbox))):
				del(specboxmask)
				specboxmask=pygame.mask.Mask((80,40+(poundbox)))
				poundbox+=5
				if poundbox > 1000:
					break
		else:
			while not thingmask.overlap(playermask2,((plrx+hitxoffsets[typ-1]),(plry+poundbox))):
				del(specboxmask)
				specboxmask=pygame.mask.Mask((80,40+(poundbox)))
				poundbox+=5
				if poundbox > 1000:
					break
	elif typ == 7:
		specboxmask=pygame.mask.Mask((140,80))
	elif typ == 9 or typ == 10 or typ == 1:
		specboxmask=pygame.mask.Mask((240,80))
	specboxmask.fill()
	if typ == 15:
		#plrx+20,  plry + poundbox
		for i in range(random.randint(10,30)):
			particle(plrx+20,plry+poundbox,random.randint(6,7),random.randint(-3,3),random.randint(-3,3),0,0,random.randint(1,3),0,random.randint(8,14),0,random.randint(20,40),0,0)
		#particle(
	if plr == 1:
		if specboxmask.overlap(playermask2,((px+hitxoffsets[typ-1]-p2x),(py+hityoffsets[typ-1]-p2y+poundbox))):
			hit = True
	else:
		if specboxmask.overlap(playermask,((p2x+hitxoffsets[typ-1]-px),(p2y-hityoffsets[typ-1]-py+poundbox))):
			hit = True
	del(specboxmask)
	if dirc:
		if plrx - othrx >= -10 or typ==7 or typ == 15 or typ ==6:
			kbx -= dmg
			kby -= (((plry-othry)/2)+5)*(1+(perc/100))
	else:
		if plrx - othrx <= 10 or typ == 7 or typ == 15 or typ == 6:
			kbx += dmg
			kby -= (((plry-othry)/2)+5)*(1+(perc/100))
			
	if typ == 16:
		if shid == 5:
			spawnminion(plrx,plry,0,0,plr-1,20)
		if shid == 6:
			spawnminion(plrx,plry,1,0,plr-1,30)
	if typ == 17:
		if typ == 17:
				if shid == 6:
					change = len(sprites)-1
				elif shid == len(sprites)-1:
					change = 6
				
				if plr == 1:
					p1id = change
					p1sprite = pygame.image.load(sprites[p1id])
					playerframes = []
					for i in range(18):
						playerframes.append(getsprite(p1sprite,i))
					playerdir = False
				else:
					p2id = change
					p2sprite = pygame.image.load(sprites[p2id])
					player2frames = []
				
					for i in range(18):		
						player2frames.append(getsprite(p2sprite,i))
					player2dir = False
	if typ==0:
		return 0
	elif hit:
		return kbx
	else:
		return 0

#effects of special other than damage		
def speceffect(typ,direc):
	effects=[0,"-",0,0,0]
	if typ == 1:
		if direc:
			effects[0]=-50
		else:
			effects[0]=40
	if typ == 4:
		effects[1]=-50
	if typ == 5:
		effects[2]=(-10)
	if typ == 6 or typ == 11:
		effects[1]=80
	if typ == 9:
		if direc:
			effects[3]=-30
		else:
			effects[3]=30
	if typ == 13:
		effects[2]=(-4)
	
	if typ == 14:
		effects[2] = 30
		effects[4] = 30
	if typ == 18:
		if direc:
			effects[0]=-60
		else:
			effects[0]=60
		effects[1] = -60
		
	return effects
	

def getsprite(sheet,frame=0,spwidth=239,spheight=179,scale=0.5):
	image = pygame.Surface((spwidth,spheight)).convert_alpha()
	image.blit(sheet,(0,0),((frame*spwidth),1,spwidth,spheight))
	image = pygame.transform.scale(image, ((spwidth*scale),(spheight*scale)))
	image.set_colorkey((255,255,255))
	return image
# 0=idle
# 1=heal 1
# 2=heal 2
# 3=parry
# 4=hit1
# 5=hit2
# 6=hitup
# 7=special
# 8=special frame 2
# 9=neutral special
#10=neutral special frame 2
#11=upspecial
#12=upspecial frame 2
# 13=walk1
# 14=walk2
# 15=walk3
# 16=walk4
# 17=walk5
frame0 = getsprite(testimg,5)
playerframes = []
player2frames = []

minions = []

def spawnminion(x,y,typ,atktyp,plr,dmg):
	#x,y,typ,attack typ, frames, attack cooldown,xvel,yvel,jumps,flip
	minimg = pygame.image.load(minionsprites[0])
	minions.append([x,y,typ,atktyp,plr,minionsprites[typ],0,0,0,1,False,dmg])

def minion():
	hurt=0
	global owies
	owies = [0,0,0,0,0,0]
	fakeowies = [0,0]
	for i in range(len(minions)):
		try:
		#if True:	
			if True:
				if minions[i][4] == 0:
					targetx = p2x
					targety = p2y
				else:
					targetx = px
					targety = py
				#mask
				minp = pygame.transform.scale(pygame.image.load("l_therizz.png"),(40,40))
				minionmask = pygame.mask.from_surface(minp)
				
				#jumps
				if targety < (minions[i][1]) and minions[i][9] > 0:
					minions[i][8] -= 40
					minions[i][9] -= 1
				
				if targetx > minions[i][0]:
					minions[i][7] += 1.5
					minions[i][10] = False
					
				else:
					minions[i][7] -= 1.5
					minions[i][10] = True
					
				
				while thingmask.overlap(minionmask,(minions[i][0],minions[i][1])):
					minions[i][1] -= 1
					minions[i][8]=0
					minions[i][9] = 1
				
				minions[i][8] += 2
				
				minions[i][0] += minions[i][7]
				minions[i][1] += minions[i][8]
				
				minions[i][7],minions[i][8] = (minions[i][7] * 0.8),(minions[i][8] *0.9)
				
				if abs(targetx - minions[i][0]) < 10 and abs(targety - minions[i][1]) < 40:
					p1parry = False
					p2parry = False
					if minions[i][10]:	
						owies[minions[i][4]] -= minions[i][11]
					else:
						owies[minions[i][4]] += minions[i][11]
					
					if minions[i][2] == 0:
						owies[(minions[i][4]+1)*2] = "ink"
						owies[((minions[i][4]+1)*2)+1] = 90
					del(minions[i])
		except:
			asher = "coconut"
			return hurt
			#return minions
			#return owies
		#return hurt
		
#playerframes = []
#player2frames = []
#for i in range(18):
	#playerframes.append(getsprite(p1sprite,i))
	#player2frames.append(getsprite(p2sprite,i))

def coverride(num,tim,org):
	if org < 1:
		cosovr = num
		cosovrt = tim

def c2override(num,tim,org):
	if org < 1:
		cosovr2 = num
		cosovr2t = tim

#shootparticle

def shootparticle(x,y,direc,typ,charge=False):
	if typ == 2:
		if charge:
			particle(x,y-30,5,0,0,direc,0,1,0,8,0,50,0,0,1-(direc/180))
		else:
			particle(x,y,4,0,0,direc,0,1,0,15,0,50,0,0,1-(direc/180))
	if typ == 4:
		particle(x,y-30,5,0,0,direc,0,1,0,8,0,50,0,0,1-(direc/180))
		
j=pygame.transform.scale(pygame.image.load("hit.svg"),(200,200))
#drawing thing
def draw(player,player2,pfade,minimgadd):
	if gamestart == 3:	
		window.blit(thing,(0,0))
		window.blit(maskimg,(0,0))
		window.blit(visual1,(0,0))
		
		#window.blit(player,(px,py))
		
		window.blit(player2frames[player2costume],(p2x-30,p2y-20))
		window.blit(playerframes[playercostume],(px-30,py-20))
		
		#minions
		for i in range(len(minions)):
			partimg=pygame.image.load(minions[i][5]).convert_alpha()
			partimg = pygame.transform.flip(partimg,minions[i][10],False)
			
			rpartimg=getsprite(partimg,minimgadd)
			w = partimg.get_width() *0.3
			h = partimg.get_height() * 0.3
			#drawnparticle = pygame.transform.rotate(pygame.transform.scale(partimg,(w*3,h*3)),particles[i][5]),(50,50)
			window.blit(rpartimg,(minions[i][0]-40,minions[i][1]-40))
			
			#window.blit(pygame.transform.rotate(pygame.transform.scale(partimg,(w*particles[i][7],h*particles[i][7])),particles[i][5]),(particles[i][0]-(w * particles[i][14]),particles[i][1]))
		
		#particles
		#x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange
		for i in range(len(particles)):
			partimg=pygame.image.load(particleimg[(particles[i][2])]).convert_alpha()
			partimg.set_alpha(255-(particles[i][8]))
			w = partimg.get_width() *0.3
			h = partimg.get_height() * 0.3
			drawnparticle = pygame.transform.rotate(pygame.transform.scale(partimg,(w*3,h*3)),particles[i][5]),(50,50)
			
			window.blit(pygame.transform.rotate(pygame.transform.scale(partimg,(w*particles[i][7],h*particles[i][7])),particles[i][5]),(particles[i][0]-(w * particles[i][14]),particles[i][1]))
			#window.blit(pygame.transform.rotate(pygame.transform.scale(pygame.image.load(particleimg[(particles[i][2])]),(50,50)),particles[i][5]),(50,50))
		
		
		#hitboxes
		#window.blit(player,(px,py))
		#window.blit(player2,(p2x,p2y))
		parryflash.set_alpha(pfade)
		p2perc=parryfade
		window.blit(p1percvis,(60,650))
		window.blit(p2percvis,(width-140,650))
		window.blit(parryflash,(0,0))
	else:
		if gamestart == 2:
			window.blit(title2,(0,0))
			window.blit(pygame.transform.scale(pygame.image.load("p1select.svg"),(80,40)),(100+(p1id*50)-20,100))
			window.blit(pygame.transform.scale(pygame.image.load("p2select.svg"),(80,40)),(100+(p2id*50)-20,100))
			for i in range(len(charactericons)):
				window.blit(pygame.transform.scale(pygame.image.load(charactericons[i]),(40,40)),(100+(i*50),100))
			window.blit(font.render(characters[p1id],0.3,(0,0,0)),(20,650))
			window.blit(getsprite(pygame.image.load(sprites[p1id]),scale=1),(20,460))
			window.blit(font.render(characters[p2id],0.3,(0,0,0)),(600,650))
			p2chimg = pygame.transform.flip(getsprite(pygame.image.load(sprites[p2id]),scale=1),True,False)
			p2chimg.set_colorkey((255,255,255))
			window.blit(p2chimg,(700,460))
		else:
			window.blit(title,(0,0))
	pygame.display.update()


def main():
	pygame.mixer.music.play()
	global xvel
	global x2vel
	global yvel
	global y2vel
	xvel,yvel,x2vel,y2vel=0,0,0,0
	
	global p1hurt
	global p2hurt
	
	global p1id
	global p2id
	
	global px
	global py
	global p2x
	global p2y
	loop = True
	clock = pygame.time.Clock()
	global gametick
	gametick = 0
	global parryflash
	global playercostume
	global player2costume
	global playerflip
	global playerflip2
	global playerdir
	global player2dir
	global atcool
	global atcool2
	global hitcycle
	global hitcycle2
	global p1perc
	global p1percvis
	global p2perc
	global p2percvis
	global p1attacking
	global p2attacking
	global cosovr
	global cosovrt
	global cosovr2
	global cosovr2t
	global p1lives
	global p2lives
	global playermask
	global playermask2
	global p1spectim
	global p2spectim
	global p1id
	global p2id
	global player2frames
	global playerframes
	playerdir = False
	player2dir = False
	playerflip = False
	playerflip2 = False
	playercostume=0
	player2costume=0
	atcool=0
	atcool2=0
	walkcycle = 0
	walkcycle2 = 0
	hitcycle = 0
	hitcycle2 = 0
	p1perc = 0
	p2perc = 0
	p1attacking=0
	p2attacking=0
	cosovrt=0
	cosovr2t=0
	p1lives=3
	p2lives=3
	p1spectim=0
	p2spectim=0
	p1spin=0
	p2spin=0
	spincos=0
	spincos2=0
	p1slamt=-1
	p2slamt=-1
	p1charge=0
	p2charge=0
	p1hurt=0
	p2hurt=0
	p1parry=False
	p2parry=False
	parryfade=0
	parry1timer=0
	parry2timer=0
	parry1hp=0
	parry2hp=0
	healtimer=0
	healtimer2=0
	healadd = 0
	pulltime = 0
	pulltime2 = 0
	minframe = 0
	p1stun = 0
	p2stun = 0
	
	
	player = pygame.transform.scale(pygame.image.load("steve.png"),(pwid,phig))
	playerbox = player.get_rect()
	playermask = pygame.mask.from_surface(player)
	
	player2 = pygame.transform.scale(pygame.image.load("l_therizz.png"),(pwid,phig))
	playerbox2 = player2.get_rect()
	playermask2 = pygame.mask.from_surface(player2)
	
	jumps=2
	jumps2=2
	jumpc=True
	jumpc2=True
	global gamestart
	
	while loop:
		
		clock.tick(30)
		gametick += 1
		if atcool > (-90):
			atcool -= 1
		if atcool2 > (-90):
			atcool2 -=1
		p1attacking -= 1
		p2attacking -= 1
		cosovrt -= 1
		cosovr2t -= 1
		p1spectim -= 1
		p2spectim -= 1
		p1slamt-=1
		p2slamt-=1
		pulltime -= 1
		pulltime2 -= 1
		p1stun -= 2
		p2stun -= 2
		if gametick % 10 == 0:
			minframe += 1
			minframe = minframe % 2 
		gametick = gametick % 30
		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				loop = False
				break
		keys = pygame.key.get_pressed()
		
		if gamestart == 0:
			draw(0,0,0,0)	
			if keys[pygame.K_SPACE]:
				gamestart = 1
			continue
		
		if gamestart == 1:
			if not keys[pygame.K_SPACE]:
				#character select setup
				gamestart = 2
			continue
		
		#character select
		if gamestart == 2:
			if keys[pygame.K_d]:
				p1id += 1
				p1id = p1id % (len(characters)-0)
				time.sleep(0.1)
			if keys[pygame.K_a]:
				p1id -= 1
				if p1id < 0:
					p1id = len(characters)-	1
				time.sleep(0.1)
			if keys[pygame.K_l]:
				p2id += 1
				p2id = p2id % (len(characters)-0)
				time.sleep(0.1)
			if keys[pygame.K_j]:
				p2id -= 1
				if p2id < 0:
					p2id = len(characters)-1
				time.sleep(0.1)
			draw(0,0,0,0)	
			if keys[pygame.K_SPACE]:
				p1sprite = pygame.image.load(sprites[p1id])
				p2sprite = pygame.image.load(sprites[p2id])
				playerframes = []
				player2frames = []
				for i in range(18):
					playerframes.append(getsprite(p1sprite,i))
					player2frames.append(getsprite(p2sprite,i))
				gamestart = 3
				pygame.mixer.music.stop()
			continue
		
		for i in range(len(p1debuffs)):
			try:
				p1debufft[i] -= 1
				if p1debufft[i] < 1:
					del p1debufft[i]
					del p1debuffs[i] 
			except:
				break
		for i in range(len(p2debuffs)):
			try:
				p2debufft[i] -= 1
				if p2debufft[i] < 1:
					del p2debufft[i]
					del p2debuffs[i]
			except:
				break
		
	#friction
		xvel= xvel * 0.8
		x2vel=x2vel*0.8
		yvel= yvel * 0.9
		y2vel=y2vel*0.9
		
		p1stun = -200
		p2stun = -200
	#healtimer
		if abs(round(xvel,2)) + abs(round(yvel,2)) == 0 and not keys[pygame.K_q] and not keys[pygame.K_s] and not keys[pygame.K_e]:
			healtimer +=1
		else:
			healtimer = 0
		if abs(round(x2vel,2)) + abs(round(y2vel,2)) == 0 and not keys[pygame.K_k] and not keys[pygame.K_u] and not keys[pygame.K_o]:
			healtimer2 +=1
		else:
			healtimer2=0
	#heal
		if (healtimer > 60 or (healtimer > 1 and p1id == len(sprites)-1)) and gametick % 6 == 0 and p1perc > 0:
			p1perc -= 1
			if p1id == len(sprites)-1:
				p1perc -= 1
			#x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange
			particle(px+random.randint(1,60),py+random.randint(1,60),2,0,-4,90,0,0.5,0,20,0,50,0.01,0.5)
			cosovr= 1 + healadd
			cosovrt = 10
		if (healtimer2 > 60 or (healtimer2 > 1 and p2id == len(sprites)-1)) and gametick % 6 == 0 and p2perc > 0:
			p2perc -= 1
			if p2id == len(sprites)-1:
				p2perc -= 1
			particle(p2x+random.randint(1,60),p2y+random.randint(1,60),2,0,-4,90,0,0.5,0,20,0,50,0.01,0.5)
			cosovr2= 1 + healadd
			cosovr2t = 10
	#p1 controls
		if p1stun < 1 and keys[pygame.K_q] and p1spectim <1 or p1slamt == 0 or p1charge > 0: 
			if p1charge > 0 or ((nspecs[p1id]==8 or nspecs[p1id]==12) and not keys[pygame.K_w] and not keys[pygame.K_a] and not keys[pygame.K_d]):
				if p1charge < 90:
					p1charge += 1
				
				styp = 0
				spdm = 0
				cos = 9
			elif p1slamt == 0:
				styp = 11
				cos = 12
				spdm = uspecsdmg[p1id]
			else:
				if keys[pygame.K_a] or keys[pygame.K_d]:
					styp=sspecs[p1id]
					cos=7
					spdm=sspecsdmg[p1id]
				elif keys[pygame.K_w]:
					if uspecs[p1id] == 11:
						p1slamt=10
						#yvel =40
						styp =4
					else:
						styp=uspecs[p1id]
					cos=11
					spdm=uspecsdmg[p1id]
				else:
					styp=nspecs[p1id]
					cos=9
					spdm=nspecsdmg[p1id]
				if styp==7:
					p1spin=1
			damg = special(px,py,p2x,p2y,styp,spdm,playerdir,1,p2perc,p2parry)
			p2hurt += damg
			y2vel -= damg / 2
			eff=speceffect(styp,playerdir)
			xvel+=eff[0]
			if not eff[1]=="-":
				yvel=eff[1]
			if styp == 10:
				pulltime = 4
			p1perc += eff[2]
			p2perc += eff[4]
			px+= eff[3]
			time.sleep(eff[3])
			if styp == 17:
				p1spectim = 9
			else:
				p1spectim =91
			cosovr = cos
			cosovrt = 12
		
		if pulltime == 1:
			if nspecs[p1id]==10:
				cosovr= 10
			else:
				cosovr = 8
			cosovrt = 12
		
		if p1charge > 0 and not keys[pygame.K_q]:
			#change
			damg = special(px,py,p2x,p2y,nspecs[p1id],p1charge * nspecsdmg[p1id],playerdir,1,p2perc,p2parry)
			p2hurt += damg
			y2vel -= damg / 2
			p1spectim =91
			cosovr = 10
			cosovrt = 12
			p1charge = 0
		
		if keys[pygame.K_s] and atcool < 1 and p1stun < 1:
			p1parry = False
			atcool = 16
			p1attacking = 8
			hitcycle += 1
			hitcycle = hitcycle % 2
			if keys[pygame.K_w]:
				p1hboxmask=pygame.mask.Mask((40,120))
				p1hittyp = 1
				if cosovrt < 1:
					cosovr = 6
					cosovrt = 8
			else:
				p1hittyp=0
				p1hboxmask=pygame.mask.Mask((180,120))
				
			p1hboxmask.fill()
			if p1hboxmask.overlap(playermask2,((px+60-p2x),(py+20-p2y))) and p1hittyp==0 or p1hboxmask.overlap(playermask2,((px+0-p2x),(py-80-p2y))) and p1hittyp==1:
				if playerdir:
					if px - p2x >= -20:
						p2hurt -= (20-(atcool/15))
						
				else:
					if px - p2x  < 20:	
						p2hurt += (20-(atcool/15))
				y2vel -= (((py-p2y)/2)+5)*(1+(p2perc/100))
			del(p1hboxmask)
		p1parry=False
		if keys[pygame.K_e] and p1stun < 1:
			p1parry=True
			cosovr=3
			cosovrt=1
			parry1timer += 1
			atcool += 1
		else:
			if parry1hp > 0:
				parry1hp -= 1
			parry1timer =0
		
		if keys[pygame.K_a]:
			if "ink" in p1debuffs:
				xvel -= 1
			else:
				xvel -= 2
			if p1id == len(sprites)-1:
				xvel -= 1
			playerflip = True
			if gametick % 3==0:
				walkcycle += 1
				walkcycle = walkcycle % 5
				playercostume=13+walkcycle
		if keys[pygame.K_d]:
			if "ink" in p1debuffs:
				xvel += 1
			else:
				xvel += 2
			if p1id == len(sprites)-1:
				xvel += 1
			playerflip = False
			if gametick % 3==0:
				walkcycle += 1
				walkcycle = walkcycle % 5
				playercostume=13+walkcycle
			
			
		if keys[pygame.K_w] and jumps > 0 and jumpc:
			if "ink" in p1debuffs:
				yvel = -20
			else:
				yvel = -30
			jumps -= 1
			jumpc = False
			
	#p2 controls
		if p2stun < 1 and keys[pygame.K_u] and p2spectim <1 or p2slamt == 0 or p2charge > 0: 
			if p2charge > 0 or ((nspecs[p2id]==8 or nspecs[p2id]==12) and not keys[pygame.K_i] and not keys[pygame.K_j] and not keys[pygame.K_l]):
				if p2charge < 90:
					p2charge += 1
				
				styp = 0
				spdm = 0
				cos = 9
				
			elif p2slamt == 0:
				styp = 11
				cos = 12
				spdm = uspecsdmg[p2id]
			else:
				if keys[pygame.K_j] or keys[pygame.K_l]:
					styp=sspecs[p2id]
					cos=7
					spdm=sspecsdmg[p2id]
				elif keys[pygame.K_i]:
					if uspecs[p2id] == 11:
						p2slamt=10
						#y2vel +=40
						styp =4
					else:
						styp=uspecs[p2id]
					cos=11
					spdm=uspecsdmg[p2id]
				else:
					styp=nspecs[p2id]
					cos=9
					spdm=nspecsdmg[p2id]
				if styp==7:
					p2spin=1
			damg = special(p2x,p2y,px,py,styp,spdm,player2dir,2,p1perc,p1parry)
			p1hurt += damg
			yvel -= damg / 2
			eff=speceffect(styp,player2dir)
			x2vel+=eff[0]
			if not eff[1]=="-":
				y2vel=eff[1]
			if styp == 10:
				pulltime2 = 4
			p2perc += eff[2]
			p1perc += eff[4]
			p2x+= eff[3]
			time.sleep(eff[3])
			if styp == 17:
				p2spectim = 9
			else:
				p2spectim =91
			cosovr2 = cos
			cosovr2t = 12
		
		if pulltime2 == 1:
			if nspecs[p2id]==10:
				cosovr2= 10
			else:
				cosovr2 = 8
			cosovr2t = 12
			
		if p2charge > 0 and not keys[pygame.K_u]:
			damg = special(p2x,p2y,px,py,nspecs[p2id],p2charge * nspecsdmg[p2id],player2dir,2,p1perc,p1parry)
			p1hurt += damg
			yvel -= damg / 2
			p2spectim =91
			cosovr2 = 10
			cosovr2t = 12
			p2charge = 0
		
		if keys[pygame.K_k] and atcool2 < 1 and p2stun < 1:
			p2parry = False
			atcool2 = 16
			p2attacking = 8
			hitcycle2 += 1
			hitcycle2 = hitcycle2 % 2
			if keys[pygame.K_i]:
				p2hboxmask=pygame.mask.Mask((40,120))
				p2hittyp = 1
				if cosovr2t < 1:
					cosovr2 = 6
					cosovr2t = 8
			else:
				p2hboxmask=pygame.mask.Mask((180,120))
				p2hittyp = 0
			p2hboxmask.fill()
			if p2hboxmask.overlap(playermask,((p2x+60-px),(p2y+20-py)))and p2hittyp==0 or p2hboxmask.overlap(playermask,((p2x-0-px),(p2y-120-py)))and p2hittyp==1:
				if player2dir:
					if p2x - px >= -20:
						p1hurt -= (20-(atcool2/15))
				else:
					if p2x - px  < 20:	
						p1hurt += (20-(atcool2/15))
				yvel -= (((p2y-py)/2)+5)*(1+(p1perc/100))
			del(p2hboxmask)
		
		p2parry=False
		if keys[pygame.K_o] and p2stun < 1:
			p2parry=True
			cosovr2=3
			cosovr2t=1
			parry2timer += 1
			atcool2 += 1
		else:
			if parry2hp > 0:
				parry2hp -= 1
			parry2timer = 0
		
		if keys[pygame.K_j]:
			if "ink" in p2debuffs:
				x2vel -= 1
			else:
				x2vel -= 2
			if p2id == len(sprites)-1:
				x2vel -= 1
			playerflip2 = True
			if gametick % 3==0:
				walkcycle2 += 1
				walkcycle2 = walkcycle2 % 5
				player2costume=13+walkcycle2
		if keys[pygame.K_l]:
			if "ink" in p2debuffs:
				x2vel += 1
			else:
				x2vel += 2
			if p2id == len(sprites)-1:
				x2vel += 1
			playerflip2 = False
			if gametick % 3==0:
				walkcycle2 += 1
				walkcycle2 = walkcycle2 % 5
				player2costume=13+walkcycle2
			
		if keys[pygame.K_i] and jumps2 > 0 and jumpc2:
			if "ink" in p2debuffs:
				y2vel = -20
			else:
				y2vel = -30
			
			jumps2 -= 1
			jumpc2 = False
	
	#Keypress handling
		if not keys[pygame.K_w]:
			jumpc = True
		if not keys[pygame.K_i]:
			jumpc2 = True
		
		if playerdir != playerflip:
			for i in range(len(playerframes)):
				playerframes[i]=pygame.transform.flip(playerframes[i],True,False)
				playerframes[i].set_colorkey((255,255,255))
			playerdir = playerflip
		
		if player2dir != playerflip2:
			for i in range(len(player2frames)):
				player2frames[i]=pygame.transform.flip(player2frames[i],True,False)
				player2frames[i].set_colorkey((255,255,255))
			player2dir = playerflip2
			
		if gametick % 10 == 0:
			healadd += 1
			healadd = healadd % 2
		
		
		
		yvel += 2
		y2vel += 2
		
		if round(xvel)==0:
			playercostume=0 
		if round(x2vel)==0:
			player2costume=0
		if p1attacking > 0:
			playercostume=4+hitcycle
		if p2attacking > 0:
			player2costume=4+hitcycle2
		if cosovrt > 0:
			if p1spin == 0:
				spincos=0
			if p1spin == 1 and gametick % 3 == 0:
				spincos+=1
				spincos=spincos%2
			if p1spin != 0:
				playercostume=cosovr+spincos
			else:
				playercostume=cosovr
		else:
			p1spin=0
		if cosovr2t > 0:
			if p2spin == 0:
				spincos2=0
			if p2spin == 1 and gametick %3 == 0:
				spincos2 +=1
				spincos2=spincos2 %2
			if p2spin != 0:
				player2costume=cosovr2+spincos2
			else:
				player2costume=cosovr2
		else:
			p2spin=0
		
		minion()
		if owies != None:
			p2hurt += owies[0]
			if owies[0] != 0:
				p2parry = False
			p1hurt += owies[1]
			if owies[1] != 0:
				p1parry = False
			if owies[2] != 0:
				p2debuffs.append(owies[2])
				p2debufft.append(owies[3])
			if owies[4] != 0:
				p1debuffs.append(owies[4])
				p1debufft.append(owies[5])
			
		#hurt managing
		if p1parry and p1hurt != 0:
			if parry1hp < 20 and abs(p1hurt) < 61:
				if p1id==7:
					p1spectim=0
				if parry1timer < 3:
					p2hurt += (p1hurt) * -1
					parryfade=160
					parryflash.set_alpha(160)
					draw(player,player2,160,minframe)
					time.sleep(0.3)
					parry1hp += abs(p1hurt) // 3
					p2stun += 8
				else:
					p2hurt += (p1hurt // 3) * -1
					#x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange
					particle(px-75,py-75,1,0,0,random.randint(1,360),0,3,0,20,0,50,0.01,0.5)
					parry1hp += abs(p1hurt)
					
				x2vel += p2hurt*(1+(p2perc/100))
				p2perc += abs(round(p2hurt / 5))
				yvel = 0
				p2stun += 4
					
			else:
				if abs(p1hurt) < 61:
					parry1hp += abs(p1hurt)
				p1hurt += parry1hp*(p1hurt/abs(p1hurt))
				xvel += p1hurt*(1+(p1perc/100))
				p1perc += abs(round(p1hurt / 5))
				p1stun += 40
		else:
			xvel += p1hurt*(1+(p1perc/100))
			p1perc += abs(round(p1hurt / 5))
			p1stun += 5
		
		if p2parry and p2hurt != 0:
			if parry2hp < 20 and abs(p2hurt) < 61:
				if p2id==7:
					p2spectim=0
				if parry2timer < 3:	
					p1hurt += abs(p2hurt) * -1
					parryfade = 160
					parryflash.set_alpha(160)
					draw(player,player2,160,minframe)
					time.sleep(0.3)
					parry2hp += abs(p2hurt // 3)
					p1stun += 8
				
				else:
					p1hurt += (p2hurt // 3) * -1
					#x,y,typ,xspeed,yspeed,dirc,grav,big,fade,fadechange,fric,lifetime,bigchange,dirchange
					particle(p2x-75,p2y-75,1,0,0,random.randint(1,360),0,3,0,20,0,50,0.01,0.5)
					parry2hp += abs(p2hurt)
				xvel += p1hurt*(1+(p1perc/100))
				p1perc += abs(round(p1hurt / 5))
				y2vel = 0
				p1stun += 4
			else:
				if abs(p2hurt) < 61:
					parry2hp += abs(p2hurt)
				p2hurt += parry2hp*(p2hurt/abs(p2hurt))
				x2vel += p2hurt*(1+(p2perc/100))
				p2perc += abs(round(p2hurt / 5))
				p2stun += 40
		else:
			x2vel += p2hurt*(1+(p2perc/100))
			p2perc += abs(round(p2hurt / 5))
			p2stun += 5
		
		if p1hurt != 0:
			for i in range(random.randint(2+abs(round((p1hurt*(1+(p1perc/100))) / 10)),7+abs(round((p1hurt*(1+(p1perc/100))) / 10)))):
				particle(px,py,3,random.randint(-10,10),random.randint(-10,10),90,0,0.4,random.randint(0,100),20,0,50,0,3)
		if p2hurt != 0:
			for i in range(random.randint(2+abs(round((p2hurt*(1+(p2perc/100))) / 10)),7+abs(round((p2hurt*(1+(p2perc/100))) / 10)))):
				particle(p2x,p2y,3,random.randint(-10,10),random.randint(-10,10),90,0,0.4,random.randint(0,100),20,0,50,0,3)
		
		if p1id == len(sprites) - 1:
			particle(px+random.randint(0,40),py+random.randint(0,40),8,random.randint(-1,1),random.randint(-1,1),90,5,0.4,random.randint(0,100),20,0,50,0,3)
		if p2id == len(sprites) - 1:
			particle(p2x+random.randint(0,40),p2y+random.randint(0,40),8,random.randint(-1,1),random.randint(-1,1),90,5,0.4,random.randint(0,100),20,0,50,0,3)
		#debuff particles
		for i in range(len(p1debuffs)):
			particle(px+random.randint(0,40),py+random.randint(0,40),debuffparticles[p1debuffs[i]],random.randint(-1,1),random.randint(-1,1),90,5,0.4,random.randint(0,100),20,0,50,0,3)
		for i in range(len(p2debuffs)):
			particle(p2x+random.randint(0,40),p2y+random.randint(0,40),debuffparticles[p2debuffs[i]],random.randint(-1,1),random.randint(-1,1),90,5,0.4,random.randint(0,100),20,0,50,0,3)	
			#particle(
		p1hurt,p2hurt=0,0
		px += xvel
		p2x += x2vel
		py += yvel
		p2y += y2vel
		
		
		while thingmask.overlap(playermask,(0+px,0+py)):
			py -= 1
			yvel=0
			jumps=2
		while thingmask.overlap(playermask2,(p2x,p2y)):
			p2y -= 1
			y2vel = 0
			jumps2 = 2
		
		p1percvis = font.render(str(p1perc)+"%",1,(((20+p1perc)%250),200,200-(p1perc%100)))
		p2percvis = font.render(str(p2perc)+"%",1,(((20+p2perc)%250),200,200-(p2perc%100)))
		
		#DEEAATHHH!!
		if py > 1300 or py < -500:
			if p1lives>1:
				p1lives -= 1
				p1perc = 0
				px,py=width/3,height/3
				xvel,yvel=0,0
		if p2y > 1300 or p2y < -500:
			if p2lives>1:
				p2lives -= 1
				p2perc = 0
				p2x,p2y=(width/3)*2,height/3
				x2vel,y2vel=0,0
		#parry flash fade
		if parryfade > 0:
			parryfade -= 20
		parryflash.set_alpha(100)
			
		particles=processparticles("a")
		#minion was here
		
		#debuff damage
		if "greenflame" in p1debuffs and (random.randint(1,15) == 3):
			p1perc += 1
		if "greenflame" in p2debuffs and (random.randint(1,15) == 3):
			p2perc += 1
		
		draw(player,player2,parryfade,minframe)
		
	pygame.quit()

if __name__ == "__main__":
	main()
