from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# 内存数据库
students = []
courses = []
enrollments = []

# 全局ID计数器
student_id_counter = 1
course_id_counter = 1
enrollment_id_counter = 1

@app.route('/')
def index():
    return render_template('index.html')

# 学生管理
@app.route('/students')
def student_list():
    return render_template('students.html', students=students)

@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    global student_id_counter
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        student = {
            'id': student_id_counter,
            'name': name,
            'email': email
        }
        students.append(student)
        student_id_counter += 1
        return redirect(url_for('student_list'))
    return render_template('add_student.html')

@app.route('/students/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    student = next((s for s in students if s['id'] == id), None)
    if not student:
        return redirect(url_for('student_list'))
    
    if request.method == 'POST':
        student['name'] = request.form['name']
        student['email'] = request.form['email']
        return redirect(url_for('student_list'))
    
    return render_template('edit_student.html', student=student)

@app.route('/students/delete/<int:id>')
def delete_student(id):
    global students
    students = [s for s in students if s['id'] != id]
    return redirect(url_for('student_list'))

# 课程管理
@app.route('/courses')
def course_list():
    return render_template('courses.html', courses=courses)

@app.route('/courses/add', methods=['GET', 'POST'])
def add_course():
    global course_id_counter
    if request.method == 'POST':
        name = request.form['name']
        teacher = request.form['teacher']
        course = {
            'id': course_id_counter,
            'name': name,
            'teacher': teacher
        }
        courses.append(course)
        course_id_counter += 1
        return redirect(url_for('course_list'))
    return render_template('add_course.html')

@app.route('/courses/edit/<int:id>', methods=['GET', 'POST'])
def edit_course(id):
    course = next((c for c in courses if c['id'] == id), None)
    if not course:
        return redirect(url_for('course_list'))
    
    if request.method == 'POST':
        course['name'] = request.form['name']
        course['teacher'] = request.form['teacher']
        return redirect(url_for('course_list'))
    
    return render_template('edit_course.html', course=course)

@app.route('/courses/delete/<int:id>')
def delete_course(id):
    global courses
    courses = [c for c in courses if c['id'] != id]
    return redirect(url_for('course_list'))

# 报课管理
@app.route('/enrollments')
def enrollment_list():
    # 关联学生和课程信息
    enrollment_details = []
    for enrollment in enrollments:
        student = next((s for s in students if s['id'] == enrollment['student_id']), None)
        course = next((c for c in courses if c['id'] == enrollment['course_id']), None)
        if student and course:
            enrollment_details.append({
                'id': enrollment['id'],
                'student_name': student['name'],
                'course_name': course['name'],
                'student_id': student['id'],
                'course_id': course['id']
            })
    return render_template('enrollments.html', enrollments=enrollment_details)

@app.route('/enrollments/add', methods=['GET', 'POST'])
def add_enrollment():
    global enrollment_id_counter
    if request.method == 'POST':
        student_id = int(request.form['student_id'])
        course_id = int(request.form['course_id'])
        
        # 检查学生和课程是否存在
        student_exists = any(s['id'] == student_id for s in students)
        course_exists = any(c['id'] == course_id for c in courses)
        
        if student_exists and course_exists:
            enrollment = {
                'id': enrollment_id_counter,
                'student_id': student_id,
                'course_id': course_id
            }
            enrollments.append(enrollment)
            enrollment_id_counter += 1
            return redirect(url_for('enrollment_list'))
    
    return render_template('add_enrollment.html', students=students, courses=courses)

@app.route('/enrollments/delete/<int:id>')
def delete_enrollment(id):
    global enrollments
    enrollments = [e for e in enrollments if e['id'] != id]
    return redirect(url_for('enrollment_list'))

if __name__ == '__main__':
    app.run(debug=True)