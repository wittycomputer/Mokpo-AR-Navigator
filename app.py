from flask import Flask, render_template, jsonify

app = Flask(__name__)

# 목포대학교 정보 데이터 (Mock Data: 실제로는 DB에서 가져올 수 있음)
university_info = {
    "name": "목포대학교 (Mokpo National University)",
    "description": "세계를 향해 미래를 향해 도약하는 지역중심 국립대학",
    "departments": ["컴퓨터공학부", "정보보안학과", "소프트웨어학과", "인공지능학과"],
    "employment_rate": "취업률 우수",
    "vision": "지역과 더불어 세계로 미래로"
}

# 메인 웹 페이지 서빙 (이제 AR 카메라가 메인)
@app.route('/')
def index():
    return render_template('ar_view.html')

# 목포대학교 정보 웹사이트 서빙
@app.route('/info')
def info_view():
    return render_template('index.html')

# 프론트엔드(AR)에서 정보를 요청할 때 응답하는 REST API
@app.route('/api/info')
def get_info():
    return jsonify(university_info)

if __name__ == '__main__':
    print("======================================================")
    print("목포대 AR 서버가 실행되었습니다!")
    print("스마트폰이나 PC 브라우저에서 http://127.0.0.1:5000 으로 접속하세요.")
    print("======================================================")
    # 로컬 테스트용. (주의: 스마트폰에서 카메라를 쓰려면 HTTPS 환경이나 localhost 여야 합니다.)
    app.run(host='0.0.0.0', port=5000, debug=True)
