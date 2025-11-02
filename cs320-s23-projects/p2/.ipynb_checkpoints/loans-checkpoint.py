import json
import zipfile
from io import TextIOWrapper
import csv
race_lookup = {
    "1": "American Indian or Alaska Native",
    "2": "Asian",
    "21": "Asian Indian",
    "22": "Chinese",
    "23": "Filipino",
    "24": "Japanese",
    "25": "Korean",
    "26": "Vietnamese",
    "27": "Other Asian",
    "3": "Black or African American",
    "4": "Native Hawaiian or Other Pacific Islander",
    "41": "Native Hawaiian",
    "42": "Guamanian or Chamorro",
    "43": "Samoan",
    "44": "Other Pacific Islander",
    "5": "White",
}
class Applicant:
    def __init__(self, age, race):
        try:
            self.age = int(age)
        except: 
            
            self.age = (age)
        self.race = set()
        for r in race:
            
            if r in race_lookup.keys():
                self.race.add(race_lookup[r])
            
    def __repr__(self):
            return f"Applicant({repr(self.age)}, {list(self.race)})"
        
    def lower_age(self):
        if self.age.startswith('<') or self.age.startswith('>'):
            return int(self.age[1:])
        else:
            return int(self.age.split('-')[0])
        
    def __lt__(self, other):
        return self.lower_age() < other.lower_age()

class Loan:
    def __init__(self, values):
        if values["loan_amount"] != 'NA' and values["loan_amount"] != 'Exempt':
            self.loan_amount = float(values["loan_amount"])
        else:
            self.loan_amount = -1
        if values["property_value"] != 'NA' and values["property_value"] != 'Exempt':
            self.property_value = float(values["property_value"])
        else:
            self.property_value = -1
        if values["interest_rate"] != 'NA' and values["interest_rate"] != 'Exempt':
            self.interest_rate = float(values["interest_rate"])
        else:
            self.interest_rate = -1
        if values["co-applicant_age"] != "9999":     
            self.applicants = [Applicant( values["applicant_age"], [values["applicant_race-1"], values["applicant_race-2"], values["applicant_race-3"], values["applicant_race-4"], values["applicant_race-5"]]), Applicant( (values["co-applicant_age"]), [values["co-applicant_race-1"], values["co-applicant_race-2"], values["co-applicant_race-3"], values["co-applicant_race-4"], values["co-applicant_race-5"]])]
        else:
            self.applicants = [Applicant( (values["applicant_age"]), [values["applicant_race-1"], values["applicant_race-2"], values["applicant_race-3"], values["applicant_race-4"], values["applicant_race-5"]])]
        # add lines here
    def __str__(self):
        return f"<Loan: {self.interest_rate}% on ${self.property_value} with {len(self.applicants)} applicant(s)>"
    def __repr__(self):
        return f"<Loan: {self.interest_rate}% on ${self.property_value} with {len(self.applicants)} applicant(s)>"
        
    def yearly_amounts(self, yearly_payment):
    # TODO: assert interest and amount are positive
        assert self.interest_rate >= 0 and self.loan_amount >= 0 
        amt = self.loan_amount
        while amt > 0:
            yield amt
            amt = (amt + amt*(self.interest_rate/100)) 
            amt = amt - yearly_payment
            # TODO: add interest rate multiplied by amt to amt
            # TODO: subtract yearly payment from amt
class Bank():
    def __init__(self,name):
        self.lend = []
        with open('banks.json') as f:
            data = json.load(f)
        for dict_ in data:
            if name in dict_.values(): #find the name of the bank and mathc that with its lei
                self.lei = dict_['lei']
                
                zf = zipfile.ZipFile("wi.zip")
                f =  zf.open("wi.csv")
                reader = csv.DictReader(TextIOWrapper(f))
                for row in reader:             #search the zipfile for the data mathcing the bank... matching the lei to data
                    if self.lei == row['lei']:
                        self.lend.append(Loan(row))
                        
                zf.close()
                f.close()
    def __len__(self):
        return len(self.lend)
    
    def __getitem__(self, key):
        return self.lend[key]
    #def __str__(self):
     #   return f"Loans: {self.lend}"