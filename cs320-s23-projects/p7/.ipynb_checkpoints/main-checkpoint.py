# project: p7
# submitter: dhuppert
# partner: none
# hours: 5
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.preprocessing import PolynomialFeatures
import pandas as pd
class UserPredictor():
    def __init__(self):
        self.model = Pipeline([
            ('pf', PolynomialFeatures(2)),
            ('stsc', StandardScaler()),
            ("lr", LogisticRegression()),
        ])
        self.xcols = ['past_purchase_amt', 'age', 'total time spent in pages', 'badge_value']
        
    def fit(self, train_users, train_logs, train_y):
        model = self.model
        train_users['total time spent in pages'] = train_logs.groupby('user_id')['seconds'].sum().reindex(train_users['user_id']).fillna(0)
        train_users['badge_value'] = train_users['badge'].map({'bronze': 1, 'silver': 2, 'gold': 3}).fillna(0)
        xcols = self.xcols
        ycol = 'y'
        model.fit(train_users[xcols], train_y[ycol])
        return 
    
    def predict(self, test_users, test_logs):
        model = self.model
        total_time_spent = test_logs.groupby('user_id')['seconds'].sum()
        total_time_df = pd.DataFrame({'user_id': total_time_spent.index, 'total time spent in pages': total_time_spent.values})
        test_users = pd.merge(test_users, total_time_df, on='user_id', how='left')
        test_users['total time spent in pages'] = test_users['total time spent in pages'].fillna(0)
        test_users['badge_value'] = test_users['badge'].map({'bronze': 1, 'silver': 2, 'gold': 3}).fillna(0)
        xcols = self.xcols
        ycol = 'y'
        return model.predict(test_users[xcols])