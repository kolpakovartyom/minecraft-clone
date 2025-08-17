import pygame
import random
import math
import json
import os
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
import numpy as np

class Block:
    """Класс для представления блока"""
    def __init__(self, x, y, z, block_type):
        self.x, self.y, self.z = x, y, z
        self.block_type = block_type
        self.vertices = self.get_vertices()
        self.colors = self.get_colors()
        
    def get_vertices(self):
        """Получение вершин блока"""
        x, y, z = self.x, self.y, self.z
        size = 0.5
        
        # Вершины куба
        vertices = [
            # Передняя грань
            [x - size, y - size, z + size],
            [x + size, y - size, z + size],
            [x + size, y + size, z + size],
            [x - size, y + size, z + size],
            
            # Задняя грань
            [x - size, y - size, z - size],
            [x + size, y - size, z - size],
            [x + size, y + size, z - size],
            [x - size, y + size, z - size],
            
            # Левая грань
            [x - size, y - size, z - size],
            [x - size, y - size, z + size],
            [x - size, y + size, z + size],
            [x - size, y + size, z - size],
            
            # Правая грань
            [x + size, y - size, z - size],
            [x + size, y - size, z + size],
            [x + size, y + size, z + size],
            [x + size, y + size, z - size],
            
            # Верхняя грань
            [x - size, y + size, z - size],
            [x + size, y + size, z - size],
            [x + size, y + size, z + size],
            [x - size, y + size, z + size],
            
            # Нижняя грань
            [x - size, y - size, z - size],
            [x + size, y - size, z - size],
            [x + size, y - size, z + size],
            [x - size, y - size, z + size]
        ]
        
        return vertices
    
    def get_colors(self):
        """Получение цветов блока в зависимости от типа"""
        if self.block_type == 1:  # Трава
            return [(0.2, 0.8, 0.2)] * 24
        elif self.block_type == 2:  # Камень
            return [(0.5, 0.5, 0.5)] * 24
        elif self.block_type == 3:  # Дерево
            return [(0.6, 0.4, 0.2)] * 24
        elif self.block_type == 4:  # Листва
            return [(0.1, 0.6, 0.1)] * 24
        elif self.block_type == 5:  # Вода
            return [(0.2, 0.4, 0.8, 0.7)] * 24
        else:  # Земля
            return [(0.6, 0.4, 0.2)] * 24
    
    def draw(self, highlighted=False):
        """Отрисовка блока (оптимизированная)"""
        # Включаем смешивание для прозрачных блоков (вода)
        if len(self.colors[0]) == 4:
            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)
        
        # Основной цвет блока
        if highlighted:
            # Подсветка активного блока
            glColor3f(1.0, 1.0, 0.0)  # Желтый цвет для подсветки
        else:
            # Обычный цвет блока
            if len(self.colors[0]) == 4:  # С прозрачностью
                glColor4f(*self.colors[0])
            else:
                glColor3f(*self.colors[0])
        
        # Отрисовка граней блока (заполненные грани)
        glBegin(GL_QUADS)
        # Передняя грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        
        # Задняя грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        
        # Левая грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        
        # Правая грань
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        
        # Верхняя грань
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        
        # Нижняя грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        glEnd()
        
        # Отключаем смешивание
        if len(self.colors[0]) == 4:
            glDisable(GL_BLEND)
        
        # Отрисовка контуров блока (для всех блоков)
        if highlighted:
            glColor3f(0.0, 0.0, 0.0)  # Черный цвет для контуров подсвеченного блока
            glLineWidth(3.0)
        else:
            glColor3f(0.2, 0.2, 0.2)  # Темно-серый цвет для контуров обычных блоков
            glLineWidth(1.5)
        
        glBegin(GL_LINES)
        
        # Контуры куба (12 ребер)
        # Передняя грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        
        # Задняя грань
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        
        # Соединительные линии
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y - 0.5, self.z + 0.5)
        
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y - 0.5, self.z + 0.5)
        
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x + 0.5, self.y + 0.5, self.z + 0.5)
        
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z - 0.5)
        glVertex3f(self.x - 0.5, self.y + 0.5, self.z + 0.5)
        
        glEnd()
        glLineWidth(1.0)

class World:
    """Класс для управления миром"""
    def __init__(self, width, height, depth):
        self.width, self.height, self.depth = width, height, depth
        self.blocks = {}
        self.generate_world()
    
    def simple_noise_2d(self, x, z, scale=30.0):
        """Простая реализация 2D шума для генерации ландшафта"""
        # Используем синус и косинус для создания естественного ландшафта
        return (math.sin(x / scale) * 0.5 + 
                math.cos(z / (scale * 0.7)) * 0.3 + 
                math.sin((x + z) / (scale * 0.5)) * 0.2 + 
                random.uniform(-0.1, 0.1))
        
    def generate_world(self):
        """Генерация мира"""
        print("Генерация мира...")
        
        # Параметры генерации
        scale = 50.0
        octaves = 6
        persistence = 0.5
        lacunarity = 2.0
        
        # Создаем сплошной слой камня на самом нижнем уровне (y = 0)
        print("Создание каменного основания...")
        for x in range(-self.width//2, self.width//2):
            for z in range(-self.depth//2, self.depth//2):
                # Создаем сплошной слой камня на уровне y = 0
                self.blocks[(x, 0, z)] = Block(x, 0, z, 2)  # Камень
        
        for x in range(-self.width//2, self.width//2):
            for z in range(-self.depth//2, self.depth//2):
                # Генерация высоты с помощью встроенного шума
                height = int(self.simple_noise_2d(x, z, scale) * 10 + 10)
                
                for y in range(1, height):  # Начинаем с y = 1, так как y = 0 уже занят камнем
                    # Определение типа блока
                    if y == height - 1:
                        if height > 12:  # Горы
                            block_type = 2  # Камень
                        else:
                            block_type = 1  # Трава
                    elif y > height - 4:
                        block_type = 2  # Камень
                    else:
                        block_type = 0  # Земля
                    
                    # Добавление блока
                    self.blocks[(x, y, z)] = Block(x, y, z, block_type)
                
                # Генерация деревьев
                if random.random() < 0.02 and height > 8:
                    self.generate_tree(x, height, z)
                
                # Генерация воды
                if height < 8:
                    for y in range(1, 8):  # Начинаем с y = 1, чтобы не перезаписывать каменное основание
                        if y < 8:
                            self.blocks[(x, y, z)] = Block(x, y, z, 5)  # Вода
    
    def generate_tree(self, x, base_height, z):
        """Генерация дерева"""
        tree_height = random.randint(4, 7)
        
        # Ствол
        for y in range(base_height, base_height + tree_height):
            self.blocks[(x, y, z)] = Block(x, y, z, 3)  # Дерево
        
        # Листва
        for dx in range(-2, 3):
            for dy in range(-1, 3):
                for dz in range(-2, 3):
                    if abs(dx) + abs(dy) + abs(dz) <= 3:
                        leaf_x, leaf_y, leaf_z = x + dx, base_height + tree_height + dy, z + dz
                        if (leaf_x, leaf_y, leaf_z) not in self.blocks:
                            self.blocks[(leaf_x, leaf_y, leaf_z)] = Block(leaf_x, leaf_y, leaf_z, 4)
    
    def get_block(self, x, y, z):
        """Получение блока по координатам"""
        return self.blocks.get((x, y, z))
    
    def is_solid(self, x, y, z):
        """Возвращает True, если по координатам находится твердый блок (вода не твердая)"""
        block = self.get_block(x, y, z)
        if not block:
            return False
        return block.block_type != 5
    
    def set_block(self, x, y, z, block_type):
        """Установка блока"""
        if block_type == 0:  # Удаление блока
            if (x, y, z) in self.blocks:
                del self.blocks[(x, y, z)]
        else:
            self.blocks[(x, y, z)] = Block(x, y, z, block_type)
    
    def draw(self, camera, target_block=None):
        """Отрисовка мира (оптимизированная: дистанция, FOV, окклюзия)"""
        render_distance = 24  # немного увеличили, но с отсечением по FOV
        # Горизонтальный вектор направления камеры
        forward_x = math.sin(math.radians(camera.rot_y))
        forward_z = -math.cos(math.radians(camera.rot_y))
        forward_len = math.sqrt(forward_x * forward_x + forward_z * forward_z) or 1.0
        forward_x /= forward_len
        forward_z /= forward_len
        # Поле зрения по горизонтали
        half_fov_deg = 40.0
        cos_half_fov = math.cos(math.radians(half_fov_deg))
        
        for block in self.blocks.values():
            # Ограничение по дистанции
            dx = block.x - camera.x
            dy = block.y - camera.y
            dz = block.z - camera.z
            distance = math.sqrt(dx*dx + dy*dy + dz*dz)
            if distance > render_distance:
                continue
            
            # Отбрасываем блоки, полностью окруженные твердыми соседями (невидимы)
            if (self.is_solid(block.x + 1, block.y, block.z) and
                self.is_solid(block.x - 1, block.y, block.z) and
                self.is_solid(block.x, block.y + 1, block.z) and
                self.is_solid(block.x, block.y - 1, block.z) and
                self.is_solid(block.x, block.y, block.z + 1) and
                self.is_solid(block.x, block.y, block.z - 1)):
                continue
            
            # Отсечение по горизонтальному FOV
            to_x = dx
            to_z = dz
            to_len = math.sqrt(to_x*to_x + to_z*to_z)
            if to_len > 0.0001:
                cos_angle = (to_x * forward_x + to_z * forward_z) / to_len
                if cos_angle < cos_half_fov:
                    # Слишком сильно в сторону от взгляда — не рисуем
                    continue
            
            # Проверка, является ли этот блок целевым (для подсветки)
            is_target = (target_block and 
                         block.x == target_block[0] and 
                         block.y == target_block[1] and 
                         block.z == target_block[2])
            block.draw(highlighted=is_target)

class Camera:
    """Класс камеры"""
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z
        self.rot_x, self.rot_y = 0, 0
        self.speed = 0.1875  # Увеличено в 1.5 раза (было 0.125)
        self.vertical_speed = 0.375  # Скорость для пробела/шифта (в 3 раза больше обычной)
        self.mouse_sensitivity = 0.04  # Уменьшено в 5 раз (было 0.2)
        
    def update(self, keys, mouse_dx, mouse_dy):
        """Обновление камеры"""
        # Вращение камеры мышью
        self.rot_y += mouse_dx * self.mouse_sensitivity
        self.rot_x += mouse_dy * self.mouse_sensitivity
        
        # Ограничение вертикального вращения
        self.rot_x = max(-90, min(90, self.rot_x))
        
        # Движение камеры
        if keys[K_w]:
            self.x += math.sin(math.radians(self.rot_y)) * self.speed
            self.z -= math.cos(math.radians(self.rot_y)) * self.speed
        if keys[K_s]:
            self.x -= math.sin(math.radians(self.rot_y)) * self.speed
            self.z += math.cos(math.radians(self.rot_y)) * self.speed
        if keys[K_a]:
            self.x -= math.cos(math.radians(self.rot_y)) * self.speed
            self.z -= math.sin(math.radians(self.rot_y)) * self.speed
        if keys[K_d]:
            self.x += math.cos(math.radians(self.rot_y)) * self.speed
            self.z += math.sin(math.radians(self.rot_y)) * self.speed
        if keys[K_SPACE]:
            self.y += self.vertical_speed
        if keys[K_LSHIFT]:
            self.y -= self.vertical_speed
        
        # Применение трансформаций
        glLoadIdentity()
        glRotatef(self.rot_x, 1, 0, 0)
        glRotatef(self.rot_y, 0, 1, 0)
        glTranslatef(-self.x, -self.y, -self.z)

class Player:
    """Класс игрока"""
    def __init__(self, x, y, z):
        self.x, self.y, self.z = x, y, z
        self.health = 100
        self.hunger = 100
        self.inventory = []
        self.selected_block = 1  # Трава по умолчанию
        
    def update(self, world, camera):
        """Обновление игрока: надежные AABB-коллизии по осям и гравитация"""
        # Полуширины хитбокса игрока
        half_width = 0.3
        half_depth = 0.3
        half_height = 0.9
        epsilon = 0.001

        old_x, old_y, old_z = self.x, self.y, self.z
        # Если первая итерация после запуска — синхронизируемся с камерой
        if old_x == 0 and old_y == 0 and old_z == 0:
            old_x, old_y, old_z = camera.x, camera.y, camera.z

        # Смещения, сделанные камерой этим кадром
        move_dx = camera.x - old_x
        move_dy = camera.y - old_y
        move_dz = camera.z - old_z

        # Вспомогательная функция: проверка пересечения хитбокса игрока с твердыми блоками
        def collides_at(nx, ny, nz):
            min_x = nx - half_width
            max_x = nx + half_width
            min_y = ny - half_height
            max_y = ny + half_height
            min_z = nz - half_depth
            max_z = nz + half_depth

            bx_min = math.floor(min_x - 0.5)
            bx_max = math.ceil(max_x + 0.5)
            by_min = math.floor(min_y - 0.5)
            by_max = math.ceil(max_y + 0.5)
            bz_min = math.floor(min_z - 0.5)
            bz_max = math.ceil(max_z + 0.5)

            for bx in range(bx_min, bx_max + 1):
                for by in range(by_min, by_max + 1):
                    for bz in range(bz_min, bz_max + 1):
                        if world.is_solid(bx, by, bz):
                            # AABB пересечение
                            block_min_x = bx - 0.5
                            block_max_x = bx + 0.5
                            block_min_y = by - 0.5
                            block_max_y = by + 0.5
                            block_min_z = bz - 0.5
                            block_max_z = bz + 0.5
                            if (min_x < block_max_x and max_x > block_min_x and
                                min_y < block_max_y and max_y > block_min_y and
                                min_z < block_max_z and max_z > block_min_z):
                                return True
            return False

        # Разрешаем коллизии по оси X
        if move_dx != 0:
            target_x = camera.x
            if collides_at(target_x, camera.y, camera.z):
                # Ищем ближайшую допустимую позицию вплотную к блоку
                # Сканируем потенциальные блоки рядом по X
                bx = math.floor(target_x + (half_width if move_dx > 0 else -half_width))
                # Проверяем все блоки по Y/Z в окрестности
                min_y = camera.y - half_height
                max_y = camera.y + half_height
                min_z = camera.z - half_depth
                max_z = camera.z + half_depth
                by_min = math.floor(min_y - 0.5)
                by_max = math.ceil(max_y + 0.5)
                bz_min = math.floor(min_z - 0.5)
                bz_max = math.ceil(max_z + 0.5)
                if move_dx > 0:
                    # Упираемся в левую грань блока справа
                    for by in range(by_min, by_max + 1):
                        for bz in range(bz_min, bz_max + 1):
                            if world.is_solid(bx, by, bz):
                                camera.x = (bx - 0.5) - half_width - epsilon
                                break
                else:
                    # Упираемся в правую грань блока слева
                    for by in range(by_min, by_max + 1):
                        for bz in range(bz_min, bz_max + 1):
                            if world.is_solid(bx, by, bz):
                                camera.x = (bx + 0.5) + half_width + epsilon
                                break

        # Разрешаем коллизии по оси Z
        if move_dz != 0:
            target_z = camera.z
            if collides_at(camera.x, camera.y, target_z):
                bz = math.floor(target_z + (half_depth if move_dz > 0 else -half_depth))
                min_y = camera.y - half_height
                max_y = camera.y + half_height
                min_x = camera.x - half_width
                max_x = camera.x + half_width
                by_min = math.floor(min_y - 0.5)
                by_max = math.ceil(max_y + 0.5)
                bx_min = math.floor(min_x - 0.5)
                bx_max = math.ceil(max_x + 0.5)
                if move_dz > 0:
                    for by in range(by_min, by_max + 1):
                        for bx in range(bx_min, bx_max + 1):
                            if world.is_solid(bx, by, bz):
                                camera.z = (bz - 0.5) - half_depth - epsilon
                                break
                else:
                    for by in range(by_min, by_max + 1):
                        for bx in range(bx_min, bx_max + 1):
                            if world.is_solid(bx, by, bz):
                                camera.z = (bz + 0.5) + half_depth + epsilon
                                break

        # Гравитация и разрешение по оси Y
        # Простая гравитация: если под ногами нет блока и игрок не жмет пробел (подъем), опускаемся
        feet_below = math.floor((camera.y - half_height) - 0.001)
        if not world.is_solid(math.floor(camera.x), feet_below, math.floor(camera.z)):
            # Падаем вниз небольшими шагами, чтобы не пролетать сквозь блоки
            fall_step = 0.15
            new_y = camera.y - fall_step
            # Если после падения сталкиваемся — ставим на верхнюю грань блока
            if collides_at(camera.x, new_y, camera.z):
                # Находим блок прямо под игроком
                by = math.floor(new_y - half_height)
                camera.y = (by + 0.5) + half_height + epsilon
            else:
                camera.y = new_y
        else:
            # Стоим на блоке — проверим на случай проникновения
            while collides_at(camera.x, camera.y, camera.z):
                camera.y += 0.01

        # Удар головой об потолок
        if collides_at(camera.x, camera.y + 0.01, camera.z):
            # Сдвигаем вниз до касания
            while collides_at(camera.x, camera.y, camera.z):
                camera.y -= 0.01

        # Обновляем позицию игрока
        self.x, self.y, self.z = camera.x, camera.y, camera.z

class Game:
    """Основной класс игры"""
    def __init__(self):
        pygame.init()
        self.width, self.height = 1200, 800
        self.screen = pygame.display.set_mode((self.width, self.height), DOUBLEBUF | OPENGL)
        pygame.display.set_caption("Minecraft Clone - 3D Игра")
        
        # Настройка OpenGL для лучшей производительности
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_CULL_FACE)
        glClearColor(0.5, 0.7, 1.0, 1.0)  # Цвет неба
        
        # Оптимизации для FPS
        glHint(GL_PERSPECTIVE_CORRECTION_HINT, GL_FASTEST)
        glHint(GL_POLYGON_SMOOTH_HINT, GL_FASTEST)
        glHint(GL_LINE_SMOOTH_HINT, GL_FASTEST)
        
        # Отключение ненужных функций для производительности
        glDisable(GL_LIGHTING)
        glDisable(GL_TEXTURE_2D)
        glDisable(GL_BLEND)
        
        # Создание объектов игры (уменьшенный мир для лучшего FPS)
        self.world = World(60, 30, 60)  # Уменьшенный мир
        self.camera = Camera(0, 20, 0)
        self.player = Player(0, 20, 0)
        
        # Настройка проекции
        self.setup_projection()
        
        # Переменные игры
        self.clock = pygame.time.Clock()
        self.running = True
        self.paused = False
        self.fps_counter = 0
        self.fps_timer = 0
        self.target_block = None  # Блок под прицелом
        
        # Настройка мыши
        pygame.mouse.set_visible(False)
        pygame.event.set_grab(True)
        
        # UI
        self.font = pygame.font.Font(None, 36)
        self.crosshair_size = 20
        
        print("Игра загружена! Управление:")
        print("WASD - движение")
        print("Мышь - осмотр")
        print("Пробел - вверх")
        print("Shift - вниз")
        print("ЛКМ - разрушить блок")
        print("ПКМ - разместить блок")
        print("1-5 - выбор типа блока")
        print("ESC - пауза/выход")
    
    def setup_projection(self):
        """Настройка проекции"""
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()
        gluPerspective(45, self.width / self.height, 0.1, 1000.0)
        glMatrixMode(GL_MODELVIEW)
    
    def handle_events(self):
        """Обработка событий"""
        for event in pygame.event.get():
            if event.type == QUIT:
                self.running = False
            
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    if self.paused:
                        self.paused = False
                        pygame.mouse.set_visible(False)
                        pygame.event.set_grab(True)
                    else:
                        self.paused = True
                        pygame.mouse.set_visible(True)
                        pygame.event.set_grab(False)
                
                elif event.key == K_1:
                    self.player.selected_block = 1  # Трава
                elif event.key == K_2:
                    self.player.selected_block = 2  # Камень
                elif event.key == K_3:
                    self.player.selected_block = 3  # Дерево
                elif event.key == K_4:
                    self.player.selected_block = 4  # Листва
                elif event.key == K_5:
                    self.player.selected_block = 5  # Вода
            
            elif event.type == MOUSEBUTTONDOWN:
                if event.button == 1:  # ЛКМ - разрушить блок
                    self.break_block()
                elif event.button == 3:  # ПКМ - разместить блок
                    self.place_block()
    
    def get_target_block(self):
        """Получение блока под прицелом (улучшенный рейкаст)"""
        # Направление взгляда
        dx = math.sin(math.radians(self.camera.rot_y)) * math.cos(math.radians(self.camera.rot_x))
        dy = -math.sin(math.radians(self.camera.rot_x))
        dz = -math.cos(math.radians(self.camera.rot_y)) * math.cos(math.radians(self.camera.rot_x))
        
        # Рейкаст с более точным шагом
        step = 0.1
        max_distance = 6
        
        for distance in range(1, int(max_distance / step)):
            x = self.camera.x + dx * distance * step
            y = self.camera.y + dy * distance * step
            z = self.camera.z + dz * distance * step
            
            block_x, block_y, block_z = int(x), int(y), int(z)
            
            if self.world.get_block(block_x, block_y, block_z):
                return (block_x, block_y, block_z)
        
        return None
    
    def break_block(self):
        """Разрушение блока"""
        if self.target_block:
            self.world.set_block(self.target_block[0], self.target_block[1], self.target_block[2], 0)
    
    def place_block(self):
        """Размещение блока"""
        if self.target_block:
            # Размещение блока рядом с целевым блоком
            x, y, z = self.target_block
            
            # Определяем направление от игрока к целевому блоку
            dx = x - self.camera.x
            dy = y - self.camera.y
            dz = z - self.camera.z
            
            # Нормализуем вектор направления
            length = math.sqrt(dx*dx + dy*dy + dz*dz)
            if length > 0:
                dx, dy, dz = dx/length, dy/length, dz/length
                
                # Размещаем блок в противоположном направлении от целевого
                new_x = int(x - dx)
                new_y = int(y - dy)
                new_z = int(z - dz)
                
                if not self.world.get_block(new_x, new_y, new_z):
                    self.world.set_block(new_x, new_y, new_z, self.player.selected_block)
        else:
            # Если нет целевого блока, размещаем перед игроком
            x = int(self.camera.x + math.sin(math.radians(self.camera.rot_y)) * 2)
            y = int(self.camera.y)
            z = int(self.camera.z - math.cos(math.radians(self.camera.rot_y)) * 2)
            
            if not self.world.get_block(x, y, z):
                self.world.set_block(x, y, z, self.player.selected_block)
    
    def update(self):
        """Обновление игры"""
        if self.paused:
            return
        
        # Получение состояния клавиш
        keys = pygame.key.get_pressed()
        
        # Получение движения мыши
        mouse_dx, mouse_dy = pygame.mouse.get_rel()
        
        # Обновление камеры
        self.camera.update(keys, mouse_dx, mouse_dy)
        
        # Обновление игрока
        self.player.update(self.world, self.camera)
        
        # Обновление целевого блока
        self.target_block = self.get_target_block()
    
    def render(self):
        """Отрисовка игры"""
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        
        if not self.paused:
            # Отрисовка мира
            self.world.draw(self.camera, self.target_block)
        
        # Отрисовка UI
        self.render_ui()
        
        pygame.display.flip()
    
    def render_ui(self):
        """Отрисовка пользовательского интерфейса"""
        # Переключение на 2D режим для UI
        glMatrixMode(GL_PROJECTION)
        glPushMatrix()
        glLoadIdentity()
        gluOrtho2D(0, self.width, self.height, 0)
        glMatrixMode(GL_MODELVIEW)
        glPushMatrix()
        glLoadIdentity()
        
        # Отрисовка информации
        if self.paused:
            pause_text = self.font.render("ПАУЗА - Нажмите ESC для продолжения", True, (255, 255, 255))
            self.screen.blit(pause_text, (self.width//2 - pause_text.get_width()//2, self.height//2))
        else:
            # Информация о блоке
            block_names = {1: "Трава", 2: "Камень", 3: "Дерево", 4: "Листва", 5: "Вода"}
            block_text = self.font.render(f"Выбранный блок: {block_names.get(self.player.selected_block, 'Неизвестно')}", True, (255, 255, 255))
            self.screen.blit(block_text, (10, 10))
            
            # Координаты
            coord_text = self.font.render(f"X: {self.camera.x:.1f} Y: {self.camera.y:.1f} Z: {self.camera.z:.1f}", True, (255, 255, 255))
            self.screen.blit(coord_text, (10, 50))
            
            # FPS счетчик
            current_time = pygame.time.get_ticks()
            self.fps_counter += 1
            if current_time - self.fps_timer >= 1000:  # Каждую секунду
                self.current_fps = self.fps_counter
                self.fps_counter = 0
                self.fps_timer = current_time
            
            fps_text = self.font.render(f"FPS: {getattr(self, 'current_fps', 0)}", True, (0, 255, 0))
            self.screen.blit(fps_text, (10, 80))
            
            # Информация о целевом блоке
            if self.target_block:
                target_text = self.font.render(f"Цель: X:{self.target_block[0]} Y:{self.target_block[1]} Z:{self.target_block[2]}", True, (255, 255, 0))
                self.screen.blit(target_text, (10, 110))
            
            # Прицел (крестик) в центре экрана
            center_x, center_y = self.width // 2, self.height // 2
            crosshair_color = (255, 255, 255) if self.target_block else (128, 128, 128)
            
            # Горизонтальная линия прицела
            pygame.draw.line(self.screen, crosshair_color, 
                           (center_x - self.crosshair_size, center_y), 
                           (center_x + self.crosshair_size, center_y), 2)
            
            # Вертикальная линия прицела
            pygame.draw.line(self.screen, crosshair_color, 
                           (center_x, center_y - self.crosshair_size), 
                           (center_x, center_y + self.crosshair_size), 2)
            
            # Управление
            controls_text = self.font.render("1-5: выбор блока | ЛКМ: разрушить | ПКМ: разместить", True, (200, 200, 200))
            self.screen.blit(controls_text, (10, self.height - 30))
        
        # Возврат к 3D режиму
        glMatrixMode(GL_PROJECTION)
        glPopMatrix()
        glMatrixMode(GL_MODELVIEW)
        glPopMatrix()
    
    def run(self):
        """Основной цикл игры"""
        while self.running:
            self.handle_events()
            self.update()
            self.render()
            self.clock.tick(60)
        
        pygame.quit()

def main():
    """Главная функция"""
    try:
        # Запуск игры
        game = Game()
        game.run()
        
    except Exception as e:
        print(f"Критическая ошибка: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
