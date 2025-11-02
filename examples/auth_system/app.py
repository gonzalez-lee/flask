from flask import Flask, render_template, request, jsonify, redirect, url_for
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
import datetime

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = 'super-secret-key'  # 生产环境中应使用安全的密钥
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = datetime.timedelta(hours=1)

jwt = JWTManager(app)

# 内存存储用户数据
users = []
user_id_counter = 1

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # 查找用户
        for user in users:
            if user['username'] == username and user['password'] == password:
                # 创建JWT令牌
                access_token = create_access_token(identity={'id': user['id'], 'username': user['username']})
                return redirect(url_for('home', token=access_token))
        
        return render_template('login.html', error='用户名或密码错误')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        global user_id_counter
        
        username = request.form.get('username')
        password = request.form.get('password')
        email = request.form.get('email')
        
        # 检查用户名是否已存在
        for user in users:
            if user['username'] == username:
                return render_template('register.html', error='用户名已存在')
        
        # 创建新用户
        new_user = {
            'id': user_id_counter,
            'username': username,
            'password': password,
            'email': email
        }
        
        users.append(new_user)
        user_id_counter += 1
        
        return redirect(url_for('login', success='注册成功，请登录'))
    
    return render_template('register.html')

@app.route('/home')
@jwt_required()
def home():
    token = request.args.get('token')
    current_user = get_jwt_identity()
    return render_template('home.html', user=current_user, token=token)

@app.route('/api/protected')
@jwt_required()
def protected_api():
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)