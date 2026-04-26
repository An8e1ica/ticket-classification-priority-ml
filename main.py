import pandas as pd
import numpy as np


from model import *









if __name__ == "__main__":

    y_pred_cat_lr = model_cat_lr.predict(Xc_test)
    y_pred_pri_lr = model_pri_lr.predict(Xp_test)

    y_pred_cat_nb = model_nb_cat.predict(Xc_test)
    y_pred_pri_nb = model_nb_pri.predict(Xp_test)
    print("Distribuzione delle classi per categoria")
    print(df["label"].value_counts())
    print("Distribuzione delle classi per priorità")
    print(df["priority_label"].value_counts())

# valuto modello LogisticRegression
    print("ecco le valutazioni della lr:")

    print("Accuracy categoria lr:", accuracy_score(yc_test, y_pred_cat_lr))
    print("ecco la confusion matrix delle categorie con lr:")
    print (confusion_matrix (yc_test, y_pred_cat_lr))
    print("ecco la classification report delle categorie con lr:")
    print (classification_report (yc_test, y_pred_cat_lr))

    print("Accuracy priorità con lr:", accuracy_score(yp_test, y_pred_pri_lr))
    print("ecco la confusion matrix delle priorità con lr:")
    print (confusion_matrix (yp_test, y_pred_pri_lr))
    print("ecco la classification report delle priorità con lr:")
    print (classification_report (yp_test, y_pred_pri_lr))



#valuto modello Naive Bayes
    print("ecco le valutazioni di nb:")

    print("Accuracy categoria di nb:", accuracy_score(yc_test, y_pred_cat_nb))
    print("ecco la confusion matrix delle categorie con nb:")
    print (confusion_matrix (yc_test, y_pred_cat_nb))
    print("ecco la classification report delle categorie con nb:")
    print (classification_report (yc_test, y_pred_cat_nb))

    print("Accuracy priorità con nb:", accuracy_score(yp_test, y_pred_pri_nb))
    print("ecco la confusion matrix delle priorità con nb:")
    print (confusion_matrix (yp_test, y_pred_pri_nb))
    print("ecco la classification report delle priorità con nb:")
    print (classification_report (yp_test, y_pred_pri_nb))



#parole influenti e pesi con lr
    print("*" * 80)
    print("le 5 parole più influenti per label con LogisticRegression")
    print("*" * 80)
    tfidf = model_cat_lr.named_steps["tfidf"]
    clf = model_cat_lr.named_steps["clf"]
    feature_names = tfidf.get_feature_names_out()
    coefficients = clf.coef_

    top_n = 5

    for i, class_label in enumerate(clf.classes_):
        top_indices = np.argsort(coefficients[i])[-top_n:]
        top_words = [feature_names[j] for j in top_indices]

        print(f"Classe {class_label}: {top_words}")
    print("*" * 80)
    print("le 5 parole più influenti per Priority con LogisticRegression")
    print("*" * 80)
    tfidf_p = model_pri_lr.named_steps["tfidf"]
    clf_p = model_pri_lr.named_steps["clf"]
    feature_names_p = tfidf_p.get_feature_names_out()
    coefficients_p = clf_p.coef_

    top_n = 5

    for i, class_label in enumerate(clf_p.classes_):
        top_indices_p = np.argsort(coefficients_p[i])[-top_n:]
        top_words_p = [feature_names[j] for j in top_indices_p]

        print(f"Classe {class_label}: {top_words_p}")
    
#TEST DIRETTO DI UN TICKET
    print("*" * 80)
    print("proviamo tre ticket")
    print("*"*80)

    testo = "buongiorno,vorrei rinnovare l'abbonamento scade questo mese "
    testo2="salve, mi sì è bloccato l'account, non riesco ad entrare nel sito, ne ho bisogno per questa settimana"
    testo3="non riesco a inviare la fattura, ne ho bisogno entro oggi"
    print("Test:", testo)
    print("Categoria con logisticRegression:", predict_category_lr(testo))
    print("Priorità con Logistic Regression:", predict_priority_lr(testo))
    print("Categoria con Naives_Bayes:", predict_category_nb(testo))
    print("Priorità con Naives_Bayes:", predict_priority_nb(testo))

    print("Test:", testo2)
    print("Categoria con logisticRegression:", predict_category_lr(testo2))
    print("Priorità con Logistic Regression:", predict_priority_lr(testo2))
    print("Categoria con Naives_Bayes:", predict_category_nb(testo2))
    print("Priorità con Naives_Bayes:", predict_priority_nb(testo2))

    print("Test:", testo3)
    print("Categoria con logisticRegression:", predict_category_lr(testo3))
    print("Priorità con Logistic Regression:", predict_priority_lr(testo3))
    print("Categoria con Naives_Bayes:", predict_category_nb(testo3))
    print("Priorità con Naives_Bayes:", predict_priority_nb(testo3))

    #calcolo della distribuzione delle classi, utile per notare sbilanciamenti
    print(" \n")
    print("TRAIN priority:")
    print(yp_train.value_counts())

    print("\nTEST priority:")
    print(yp_test.value_counts())



    print("TRAIN categorie:")
    print(yc_train.value_counts())

    print("\nTEST categorie:")
    print(yc_test.value_counts())

    print("\nPRED priority:")
    print(pd.Series(y_pred_pri_lr).value_counts())
    print("\nPRED CATEGORIE:")
    print(pd.Series(y_pred_cat_lr).value_counts())
    #creo matrice tickets per valore probabilità di appartenenza a classe
    probac = model_cat_lr.predict_proba(Xc_test)
    probap = model_pri_lr.predict_proba(Xp_test)
    max_globalc = np.max(probac)
    min_globalc = np.min(probac)
    max_globalp = np.max(probap)
    min_globalp = np.min(probap)
    print(f"la soglia massima in categorie è {max_globalc}, quella minima è {min_globalc}\n"
          f" mentre in priorità è {max_globalp} e la minima è {min_globalp}")
    #prendo la soglia massima di ogni ticket
    maxc_per_ticket=np.max(probac, axis=1)
    maxp_per_ticket=np.max(probap, axis=1)
    print("soglia media di categoria per ticket: ", maxc_per_ticket.mean())
    print("soglia media di priorità per ticket: ", maxp_per_ticket.mean())
    incerti_c = (maxc_per_ticket < 0.75).sum()
    incerti_cperc=(incerti_c*100)/118
    incerti_p = (maxp_per_ticket < 0.75).sum()
    incerti_pperc = (incerti_p*100)/118
    casuali_c=(maxc_per_ticket < 0.50).sum()
    casuali_cperc = (casuali_c* 100)/118
    casuali_p = (maxp_per_ticket < 0.50).sum()
    casuali_pperc = (100 * casuali_p) / 118

    print (f"non hanno un livello di certezza significativa, cioè  sono sotto la soglia di 0.75 \n  nella classe categorie  {incerti_c} tickets, il  {incerti_cperc} %\n e nelle priorità {incerti_p} tickets, il  {incerti_pperc} %")
    print( f"sono stati assegnati in modo quasi casuale, cioè sotto la soglia di 0.50: \n  nelle categorie: {casuali_c} tickets, il {casuali_cperc} %",
        f"\n e nelle priorità {casuali_p} tickets, il {casuali_pperc} %")
