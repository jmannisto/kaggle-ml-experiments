import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from matplotlib.patches import Patch
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, roc_curve, roc_auc_score, precision_recall_curve, average_precision_score


def plot_rfe_rankings(rfe, feature_names, figsize=(10, 6), top_n=None):
    """
    Plot RFE feature rankings
    
    Parameters:
    -----------
    rfe : RFE object
        Fitted RFE object
    feature_names : list or array
        Names of features
    figsize : tuple
        Figure size (width, height)
    top_n : int, optional
        Show only top N features (by rank)
    """
    # Create dataframe with rankings
    ranking_df = pd.DataFrame({
        'Feature': feature_names,
        'Ranking': rfe.ranking_,
        'Selected': rfe.support_
    })
    
    # Sort by ranking
    ranking_df = ranking_df.sort_values('Ranking')
    
    # Filter top N if specified
    if top_n:
        ranking_df = ranking_df.head(top_n)
    
    # Create the plot
    plt.figure(figsize=figsize)
    
    # Color by selection status
    colors = ['green' if selected else 'coral' 
              for selected in ranking_df['Selected']]
    
    plt.barh(ranking_df['Feature'], ranking_df['Ranking'], color=colors)
    plt.xlabel('RFE Ranking (1 = Best)', fontsize=12)
    plt.ylabel('Features', fontsize=12)
    plt.title('RFE Feature Rankings', fontsize=14, fontweight='bold')
    plt.gca().invert_yaxis()  # Best features at top
    
    # Add legend
    
    legend_elements = [
        Patch(facecolor='green', label='Selected'),
        Patch(facecolor='coral', label='Not Selected')
    ]
    plt.legend(handles=legend_elements, loc='best')
    
    plt.tight_layout()
    plt.show()
    
    return ranking_df

def plot_cumulative_importance(selector, feature_names, figsize=(10, 6)):
    """
    Plot cumulative importance of features
    """
    scores_df = pd.DataFrame({
        'Feature': feature_names,
        'Score': selector.scores_,
        'Selected': selector.get_support()
    }).sort_values('Score', ascending=False)
    
    # Normalize scores to percentages
    total_score = scores_df['Score'].sum()
    scores_df['Percentage'] = (scores_df['Score'] / total_score) * 100
    scores_df['Cumulative'] = scores_df['Percentage'].cumsum()
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Plot bars
    colors = ['green' if s else 'lightgray' for s in scores_df['Selected']]
    ax.bar(range(len(scores_df)), scores_df['Percentage'], color=colors, alpha=0.6)
    
    # Plot cumulative line
    ax2 = ax.twinx()
    ax2.plot(range(len(scores_df)), scores_df['Cumulative'], 
            color='red', marker='o', linewidth=2, markersize=4)
    ax2.axhline(y=80, color='blue', linestyle='--', label='80% threshold')
    
    ax.set_xlabel('Feature Rank')
    ax.set_ylabel('Individual Importance (%)', color='black')
    ax2.set_ylabel('Cumulative Importance (%)', color='red')
    ax.set_title('Cumulative Feature Importance', fontsize=14, fontweight='bold')
    ax2.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    # Find how many features for 80% importance
    n_for_80 = (scores_df['Cumulative'] <= 80).sum() + 1
    print(f"Number of features needed for 80% cumulative importance: {n_for_80}")
    
    return scores_df

def plot_confusion_matrix(y_true, y_pred):
    cm = confusion_matrix(y_true, y_pred)
    disp = ConfusionMatrixDisplay(confusion_matrix=cm)
    
    disp.plot(cmap="Blues")
    plt.title("Confusion Matrix")
    plt.show()

def plot_roc_auc(y_true, y_proba):
    fpr, tpr, _ = roc_curve(y_true, y_proba)
    auc = roc_auc_score(y_true, y_proba)
    
    plt.figure()
    plt.plot(fpr, tpr, label=f"AUC = {auc:.3f}")
    plt.plot([0, 1], [0, 1], linestyle="--")
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.title("ROC Curve")
    plt.legend()
    plt.show()

def plot_precision_recall(y_true, y_proba):
    precision, recall, _ = precision_recall_curve(y_true, y_proba)
    ap = average_precision_score(y_true, y_proba)
    
    plt.figure()
    plt.plot(recall, precision, label=f"AP = {ap:.3f}")
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.title("Precision–Recall Curve")
    plt.legend()
    plt.show()