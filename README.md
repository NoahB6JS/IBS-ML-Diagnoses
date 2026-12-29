# IBS-ML-Diagnoses

Irritable Bowel Syndrome, also known as IBS, is a common gastrointestinal disease grouped by symptoms that affect your digestive system (intestines). Common symptoms like abdominal pain and cramps are experienced with IBS, other people also get frequent diarrhea or constipation or both.

With a doctors consultation on your bowel problems, there are four main IBS subtype categories you could fall into, as well as two special forms which are triggered by other conditions.

**The Different subtypes are as follows:** 

- IBS with constipation (IBS-C)
- IBS with diarrhea (IBS-D)
- IBS with mixed bowel habits (IBS-M)

**The more uncommon types are:**

- IBS-U (unclassified): meets criteria but stool pattern fits no subtype. ⁠
- PI-IBS: onset after a GI infection like food poisoning. ⁠
- PDV-IBS: symptoms persist after diverticulitis treatment. ⁠


For the software to diagnose the patient, it will ask several questions to build a portfolio presented to the model.

**The questions:**

1. How old are you?
2. What is your sex?
3. How many days per week do you experience abdominal pain?
4. How severe is your abdominal pain (0–10)?
5. How many days per week do you experience bloating?
6. How many bowel movements do you have per week?
7. What is your usual Bristol stool type (1–7)?
8. Is your abdominal pain related to bowel movements?
9. Have you noticed a change in bowel movement frequency?
10. Have you noticed a change in stool appearance?
11. How long have you experienced these symptoms?



**The models current capabilities:**

<img width="758" height="695" alt="image" src="https://github.com/user-attachments/assets/51fa0206-a5ed-463b-95be-11ee396f6d15" />


**The model dataset:**
- The dataset was firstly constructed by an AI agent before I could get access to a real set of records. Doing so made the training to web development process faster as it left time to get the code written even if I didnt have a real database.
- The AI dataset is made up of 2,500 records with 11 input variables.
Extra information:
- Dataset type: Simulated
- Classification: Multinomial
- Classes: 4

  

**ML Methodology:**
The model itself used logistic regression to perform multi-class classification. It was trained on a split of 80/20 for training and testing the model.
For the output the program used the predict() function to choose the highest probable result.

**Current limitations:**
This is the current performance the model is working at in its first run. Changes will be made to improve accuracy as this is its major limitation.

With each number being the patient used and whether or not it was correct.
<img width="827" height="228" alt="image" src="https://github.com/user-attachments/assets/a954afcf-13ca-4f0c-8b4e-08b7a9f91ec0" />





