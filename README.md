# Cybersecurity Financial Loss Prediction
Collaborative DS3000B academic study (March 2026), followed by a separate AI-assisted reproducibility review. See [attribution](ATTRIBUTION.md).

## Research question
Can incident attributes support useful financial loss estimation? The study compared five regression families with training-set mean and median baselines, then explored classification and feature interactions.

## Workflow
```mermaid
flowchart TD
 A[Incident dataset] --> B[Exploratory analysis]
 B --> C[70/15/15 split]
 C --> D[Scaling and encoding pipelines]
 D --> E[Model training]
 E --> F[Validation against constant baselines]
 F --> G[Held-out Random Forest evaluation]
 F --> H[Exploratory follow-up experiments]
```

## Original reported results
Validation RMSE in million USD: mean baseline 27.799; Random Forest 28.088; linear regression 28.127; gradient boosting 28.304; KNN 29.577; decision tree 40.993. Random Forest test RMSE 29.622. Classification accuracy was near chance (31.33% logistic regression and 30.89% random forest). The trained models did not outperform the mean baseline on validation.

## Review
The original interaction experiment dropped the added feature in preprocessing and changed forest depth. The revised notebook retains that experiment for historical comparison and adds a controlled comparison, excludes resolution time in a separate experiment, and tests the three proposal predictors. These are exploratory validation results, not independent confirmation. Dataset provenance and license remain unverified.

## Reproduce
Python 3.13 recommended. From the repository root, create a virtual environment, install `requirements.txt`, and follow [dataset instructions](data/README.md). Then run:
```shell
python run_analysis.py
```
Alternatively open the revised notebook in VS Code and run all cells. The original notebook is an unchanged historical artifact with a Kaggle-specific path.

## Publication status
Private preparation copy. Do not publish group notebook contents without permission. Dataset and original documents are intentionally excluded. CI validates notebook structure and Python syntax without fetching data; it does not validate model metrics.
