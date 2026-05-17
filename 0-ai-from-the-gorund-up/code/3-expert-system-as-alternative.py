
def predict (symptops): 
    ans = []
    if(symptops.get('fever') and symptops.get('high_bacteria')): ans.append(('bacterial_infection', 0.9))
    if((not symptops.get('fever')) and symptops.get('low_bacteria')): ans.append(('possible_infection', 0.5))
    if((not symptops.get('fever') and symptops.get('virus_detected'))): ans.append(('viral_infection', 0.8))
    if(symptops.get('fever') and symptops.get('virus_detected')): ans.append(('flu', 0.7))
    print(ans)

patient_1 = {'fever': True, 'high_bacteria': True, "virus_detected": False} 
patient_2 = {'fever': False, 'virus_detected': True}
patient_3 = {'fever': True, 'virus_detected': True} 

predict(patient_1)
predict(patient_2)
predict(patient_3)


