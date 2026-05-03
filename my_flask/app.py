from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/resultfun', methods=['POST'])
def resultfun():
   
    eco_class = int(request.form.get('economy', 0))
    eco_rate = int(request.form.get('eco_rate', 0))
    buss_class = int(request.form.get('business', 0))
    buss_rate = int(request.form.get('buss_rate', 0))
    first_class = int(request.form.get('first', 0))
    first_rate = int(request.form.get('first_rate', 0))
    distance = float(request.form.get('distance', 0))
    aircraft = request.form.get('aircraft_type')

    tot_passengers = eco_class+buss_class+first_class
    base_revenue = tot_passengers*(eco_class * eco_rate+ buss_class * buss_rate + first_class * first_rate) * distance

  
    surcharge = 0
    if tot_passengers > 300:
        surcharge = base_revenue * 0.10  #10%
    
    discount = 0
    if distance > 5000:                   
        discount = base_revenue * 0.05   #5%
    
    bonus = 0
    if aircraft == 'A380' and tot_passengers > 250:
        bonus = 100000

    total_revenue = base_revenue+surcharge-discount+bonus

    return render_template('result.html', 
                           base=base_revenue, 
                           surcharge=surcharge, 
                           discount=discount, 
                           bonus=bonus, 
                           total=total_revenue,
                           passengers=tot_passengers,
                           aircraft=aircraft)

if __name__ == '__main__':
    app.run(debug=True)