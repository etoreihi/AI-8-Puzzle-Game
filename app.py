# Flask-based 8-Puzzle Game Web App
# Backend: Python (Flask)
# Frontend: HTML/CSS/JavaScript

from flask import Flask, render_template, request, jsonify, send_from_directory
from PIL import Image
import os
import random
import numpy as np
import heapq
import uuid

app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
TILE_SIZE = 100
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

ROWS, COLS = 3, 3
BLANK = 0
GOAL_STATE = [[1,2,3],[4,5,6],[7,8,BLANK]]

# Ensure upload directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ---- Helper Functions ----
def split_image(image_path):
    image = Image.open(image_path).resize((TILE_SIZE * COLS, TILE_SIZE * ROWS))
    tiles = []
    for i in range(ROWS):
        for j in range(COLS):
            box = (j * TILE_SIZE, i * TILE_SIZE, (j + 1) * TILE_SIZE, (i + 1) * TILE_SIZE)
            tile = image.crop(box)
            filename = f"{uuid.uuid4().hex}.png"
            path = os.path.join(UPLOAD_FOLDER, filename)
            tile.save(path)
            if i == 2 and j == 2:
                tiles.append(None)
            else:
                tiles.append(filename)
    full_filename = f"full_{uuid.uuid4().hex}.png"
    full_path = os.path.join(UPLOAD_FOLDER, full_filename)
    image.save(full_path)
    return tiles, full_filename

def get_blank_pos(state):
    for i in range(ROWS):
        for j in range(COLS):
            if state[i][j] == BLANK:
                return i, j

def manhattan_distance(state):
    distance = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val == BLANK:
                continue
            tx, ty = divmod(val - 1, 3)
            distance += abs(i - tx) + abs(j - ty)
    return distance

class Node:
    def __init__(self, state, parent=None, cost=0):
        self.state = state
        self.parent = parent
        self.cost = cost
        self.heuristic = manhattan_distance(state)

    def __lt__(self, other):
        return (self.cost + self.heuristic) < (other.cost + other.heuristic)

def get_neighbors(state):
    x, y = get_blank_pos(state)
    moves = [(-1,0),(1,0),(0,-1),(0,1)]
    neighbors = []
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new_state = [row[:] for row in state]
            new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
            neighbors.append(new_state)
    return neighbors

def a_star(start):
    visited = set()
    queue = [Node(start)]
    while queue:
        node = heapq.heappop(queue)
        if node.state == GOAL_STATE:
            path = []
            while node:
                path.append(node.state)
                node = node.parent
            return path[::-1]
        visited.add(str(node.state))
        for neighbor in get_neighbors(node.state):
            if str(neighbor) not in visited:
                heapq.heappush(queue, Node(neighbor, node, node.cost + 1))
    return []

# ---- Flask Routes ----
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['image']
    filename = uuid.uuid4().hex + os.path.splitext(file.filename)[1]
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    file.save(filepath)
    tiles, full_image = split_image(filepath)
    state = list(range(1, 9)) + [BLANK]
    random.shuffle(state)
    grid = [state[i*3:(i+1)*3] for i in range(3)]
    return jsonify({'tiles': tiles, 'state': grid, 'full_image': full_image})

@app.route('/solve', methods=['POST'])
def solve():
    data = request.get_json()
    state = data['state']
    path = a_star(state)
    return jsonify({'solution': path})

@app.route('/static/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)