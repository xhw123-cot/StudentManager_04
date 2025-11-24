from flask import Flask, render_template, request, redirect, jsonify
import json
import os

app = Flask(__name__)

# 数据文件
DATA_FILE = 'students.json'

def load_students():
    """加载学生数据"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_students(students):
    """保存学生数据"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(students, f, ensure_ascii=False, indent=2)

@app.route('/')
def index():
    """首页 - 显示所有学生"""
    students = load_students()
    return render_template('index.html', students=students)

@app.route('/add', methods=['POST'])
def add_student():
    """添加学生"""
    students = load_students()
    
    new_student = {
        'id': len(students) + 1,
        'name': request.form['name'],
        'student_id': request.form['student_id'],
        'class_name': request.form['class_name'],
        'score': request.form['score']
    }
    
    students.append(new_student)
    save_students(students)
    return redirect('/')

@app.route('/delete/<int:student_id>')
def delete_student(student_id):
    """删除学生"""
    students = load_students()
    students = [s for s in students if s['id'] != student_id]
    save_students(students)
    return redirect('/')

@app.route('/api/students')
def api_students():
    """API接口 - 获取所有学生数据"""
    students = load_students()
    return jsonify(students)

if __name__ == '__main__':
    # 初始化示例数据
    if not os.path.exists(DATA_FILE):
        sample_students = [
            {'id': 1, 'name': '张三', 'student_id': '2024001', 'class_name': '计算机1班', 'score': '85'},
            {'id': 2, 'name': '李四', 'student_id': '2024002', 'class_name': '计算机2班', 'score': '92'}
        ]
        save_students(sample_students)
    
    app.run(debug=True, port=5000)