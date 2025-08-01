# %% [markdown]
# # Netflix Content Analysis - Modeling
# 
# This notebook focuses on building predictive models and analyzing patterns in Netflix content data.

# %%
# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# %% [markdown]
# ## 1. Data Loading and Preparation

# %%
# Load the cleaned dataset
df = pd.read_csv('../data/netflix_cleaned.csv')
print("Dataset shape:", df.shape)
df.head()

# %% [markdown]
# ## 2. Feature Engineering

# %%
# Extract features from text columns
df['genre_count'] = df['listed_in'].str.count(',') + 1
df['director_count'] = df['director'].str.count(',') + 1
df['cast_count'] = df['cast'].str.count(',') + 1

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'])
df['year_added'] = df['date_added'].dt.year
df['month_added'] = df['date_added'].dt.month

# Extract duration values
df['duration_value'] = df['duration'].str.extract('(\d+)').astype(float)
df['duration_unit'] = df['duration'].str.extract('([a-zA-Z]+)')

# Display the new features
df[['genre_count', 'director_count', 'cast_count', 'year_added', 'month_added', 'duration_value', 'duration_unit']].head()

# %% [markdown]
# ## 3. Model Building - Content Type Prediction

# %%
# Prepare features for modeling
features = ['release_year', 'duration_value', 'genre_count', 'director_count', 'cast_count', 'year_added', 'month_added']
X = df[features].fillna(0)
y = df['type']

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Random Forest model
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Make predictions
y_pred = rf_model.predict(X_test)

# Print model performance
print("Classification Report:")
print(classification_report(y_test, y_pred))

# %%
# Plot feature importance
plt.figure(figsize=(10, 6))
feature_importance = pd.DataFrame({
    'feature': features,
    'importance': rf_model.feature_importances_
})
sns.barplot(x='importance', y='feature', data=feature_importance.sort_values('importance', ascending=False))
plt.title('Feature Importance for Content Type Prediction')
plt.show()

# %% [markdown]
# ## 4. Rating Prediction Model

# %%
# Prepare features for rating prediction
rating_features = ['release_year', 'duration_value', 'genre_count', 'director_count', 'cast_count']
X_rating = df[rating_features].fillna(0)
y_rating = df['rating']

# Encode ratings
le = LabelEncoder()
y_rating_encoded = le.fit_transform(y_rating)

# Split the data
X_train_rating, X_test_rating, y_train_rating, y_test_rating = train_test_split(
    X_rating, y_rating_encoded, test_size=0.2, random_state=42
)

# Train Random Forest model for rating prediction
rf_rating_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_rating_model.fit(X_train_rating, y_train_rating)

# Make predictions
y_pred_rating = rf_rating_model.predict(X_test_rating)

# Print model performance
print("Classification Report for Rating Prediction:")
print(classification_report(y_test_rating, y_pred_rating, target_names=le.classes_))

# %% [markdown]
# ## 5. Model Insights and Conclusions

# %%
# Plot confusion matrix for content type prediction
plt.figure(figsize=(8, 6))
cm = confusion_matrix(y_test, y_pred)
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix - Content Type Prediction')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show()

# %%
# Plot confusion matrix for rating prediction
plt.figure(figsize=(12, 8))
cm_rating = confusion_matrix(y_test_rating, y_pred_rating)
sns.heatmap(cm_rating, annot=True, fmt='d', cmap='Blues')
plt.title('Confusion Matrix - Rating Prediction')
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.show() 