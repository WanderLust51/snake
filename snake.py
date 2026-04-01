import pygame
from random import random
import math
import os

# display
WIDTH = 500
HEIGHT = 500

# pygame setup
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake!')
clock = pygame.time.Clock()
running = True


class Game:

    xSquares = 0
    squareSize = 0
    apple = (0,0)

    def __init__(self,xSize):

        if xSize <= 0:
            xSize = 15
        
        self.xSquares = xSize
        self.squareSize = WIDTH / xSize

    def drawSpace(self,space):
        placing = ()
        for i in range(len(space)):
            if not placing:
                for j in range(len(space)):
                    if space[i][j]:
                        type = space[i][j]
                        placing = (i,j)
                        break

    def drawSnake(self,snake):
        i = 0
        for dot in snake:
            x = dot[0]
            y = dot[1]
            x1 = self.squareSize * x
            y1 = self.squareSize * y

            if i%2 == 0:
                pygame.draw.rect(screen,(220,220,220),(x1,y1,self.squareSize,self.squareSize))
            else:
                pygame.draw.rect(screen,(200,200,190),(x1,y1,self.squareSize,self.squareSize))

            if i == 0:
                pygame.draw.rect(screen,(200,200,190),(x1 + self.squareSize / 4 , y1 + self.squareSize / 4 , self.squareSize/2,self.squareSize/2),border_radius=5)

            i = i+1

    def drawApple(self):
        x1 = self.squareSize * self.apple[0]
        y1 = self.squareSize * self.apple[1]
        pygame.draw.rect(screen,(220,50,50),(x1,y1,self.squareSize,self.squareSize))

    def point(self,x,y):
        x1 = self.squareSize * x
        y1 = self.squareSize * y
        pygame.draw.rect(screen,(120,50,50),(x1,y1,self.squareSize,self.squareSize))

    def showRid(self):
        i = 0
        while i < WIDTH:
            i = i + self.squareSize
            pygame.draw.line(screen,(70,70,70),(i,0),(i,HEIGHT))
            pygame.draw.line(screen,(70,70,70),(0,i),(WIDTH, i))
    
    def getCoords(self,x,y):
        x1 = self.squareSize * x
        y2 = self.squareSize * y
        return (x1,y2)


class World:

    space = []
    snake = []
    xPlayer = 5
    yPlayer = 5
    direction = 1
    alive = True
    growing = False
    sendDirection = False
    nextDirection = 0

    def __init__(self, xSize):

        for i in range(xSize):
            size = []
            for j in range(xSize):
                size.append(0)
            self.space.append(size) 
        
        self.snake.append([self.xPlayer,self.yPlayer,self.direction])
        self.snake.append([self.xPlayer,self.yPlayer+1,1])
        self.snake.append([self.xPlayer,self.yPlayer+2,1])
        self.snake.append([self.xPlayer,self.yPlayer+3,1])
        self.snake.append([self.xPlayer,self.yPlayer+4,1])
        self.snake.append([self.xPlayer,self.yPlayer+5,1])        

    def snakeUpdate(self):
        headx = self.snake[0][0]
        heady = self.snake[0][1]
        tail = self.snake[-1].copy()


        # SNAKE ARRAY: [ HEAD , BODY , BODY ]
        # SNAKE ARRAY: [ [X , Y , D] , [X , Y , D] , [X , Y , D] ]
        # D = DIRECTION

        for i in range(len(self.snake)):

            if self.snake[i][2] == 1: # Moving up (directon 1)

                if i == 0: # check collide
                    nextx = headx # x position where head is about to move on
                    nexty = heady - 1 # y position where head is about to move on
                    next = self.space[nextx][nexty] # object where head is about to move or crash
                    
                    if next == 5: # Agarró manzana
                        self.growing = True
                        world.createApple()
                    if next == 0:
                        pass
                    if next in (1,2,3,4):
                        if self.snake[-1][0] != nextx or self.snake[-1][1] != nexty: # If its about to collide with the tail, doesn't die because the tail is also about to move
                            self.alive = False

                self.snake[i][1] = self.snake[i][1] - 1 # Finally updates every "i" part of snake's body

            if self.snake[i][2] == 2:

                if i == 0:
                    nextx = headx + 1
                    nexty = heady
                    next = self.space[nextx][nexty]
                    
                    if next == 5: # Agarró manzana
                        self.growing = True
                        world.createApple()
                    if next == 0:
                        pass
                    if next in (1,2,3,4):
                        if self.snake[-1][0] != nextx or self.snake[-1][1] != nexty:
                            self.alive = False

                self.snake[i][0] = self.snake[i][0] + 1

            if self.snake[i][2] == 3:

                if i == 0:
                    nextx = headx
                    nexty = heady + 1
                    next = self.space[nextx][nexty]
                    
                    if next == 5: # Agarró manzana
                        self.growing = True
                        world.createApple()

                    if next == 0:
                        pass
                    if next in (1,2,3,4):
                        if self.snake[-1][0] != nextx or self.snake[-1][1] != nexty:
                            self.alive = False

                self.snake[i][1] = self.snake[i][1] + 1

            if self.snake[i][2] == 4:

                if i == 0:
                    nextx = headx - 1
                    nexty = heady
                    next = self.space[nextx][nexty]
                    
                    if next == 5: # Agarró manzana
                        self.growing = True
                        world.createApple()
                    if next == 0:
                        pass
                    if next in (1,2,3,4):
                        if self.snake[-1][0] != nextx or self.snake[-1][1] != nexty:
                            self.alive = False           

                self.snake[i][0] = self.snake[i][0] - 1

        string = ''
        for dot in self.snake:
            string = string + str(dot[2]) + ' - '
        #print(string)

        for i in range(len(self.snake)-1):
            i=i+1
            self.snake[-1*i][2] = self.snake[-1*i-1][2]

        if self.growing:
            self.snake.append(tail)
            self.growing = False
        
        
        self.spaceUpdate()
        # print(world.snake)

    def spaceUpdate(self, symbol=0): #update 

        xSize = len(self.space)
        for i in range(xSize):            
            for j in range(xSize):
                self.space[i][j] = 0

        for i in range(len(self.snake)):
            dot = self.snake[i]
            if not symbol: symbol = dot[2]
            self.space[dot[0]][dot[1]] = symbol
        self.space[game.apple[0]][game.apple[1]] = 5

    def createApple(self):
        game.apple = (math.floor(random()*xSize),math.floor(random()*xSize))

    def changeDirection(self):
        num = self.nextDirection
        canChange = False

        if self.direction == 1 and num != 3: canChange = True
        if self.direction == 2 and num != 4: canChange = True
        if self.direction == 3 and num != 1: canChange = True
        if self.direction == 4 and num != 2: canChange = True
        if canChange:
            self.direction = num
            self.snake[0][2] = num

    def setDirection(self,num):
        self.nextDirection = num
        self.sendDirection = True

    def getBehavior(self):
        showing = []
        for dot in self.snake:
            showing.append(dot[2])
        return showing
    def getOldBehavior(self):
        showing = []
        for dot in self.old:
            showing.append(dot[2])
        return showing
    
    def getNiceSpace(self, snakeSymbol):
        niceSpace = []
        for i in range(xSize):            
            row = '|'
            for j in range(xSize):
                if not self.space[j][i]: symbol = '   '
                if self.space[j][i]: symbol = ' '+snakeSymbol+' '
                if self.space[j][i] == 5: symbol = ' '+'•'+' '
                row = row + symbol
            row = row + '|'
            niceSpace.append(row)
        
        return niceSpace


# - - - - - - - - - - - CONFIG - - - - - - - -
cooldownTime = 30
cooldown = cooldownTime
xSize = 15 # defaul: 15
game = Game(xSize)
world = World(xSize)

showSpace = 1
# 0: no game in terminal
# 1: cool looking game in terminal
# 2: game in terminal but looks odd. It's for dev purposes

# - - - - - - - - - - - CONFIG - - - - - - - -

game.apple = (3,3)

while running:

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
            world.setDirection(1)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT:
            world.setDirection(2)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN:
            world.setDirection(3)
        if event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT:
            world.setDirection(4)
        
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill((50,50,50))

    # RENDER YOUR GAME HERE

    # game.showRid()
    game.drawSpace(world.space)
    game.drawSnake(world.snake)
    game.drawApple()

    if cooldown <= 0:
        cooldown = cooldownTime

        if world.sendDirection:
            world.changeDirection()

        world.snakeUpdate()

        if not world.alive:
            running = False

        if showSpace == 1:
            os.system('cls')
            for row in world.getNiceSpace('○'):
                print(row)
        if showSpace == 2:
            os.system('cls')
            for row in world.space:
                print(row)
        
        # print(world.snake)

    else:
        cooldown = cooldown - 1

    pygame.display.flip()
    clock.tick(60)  # limits FPS to 60

pygame.quit()    