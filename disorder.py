import streamlit as st
import pandas as pd

#  Adult ADHD Self-Report Scale (ASRS v1.1)

def adult_adhd_questionnaire():
    st.header("Adult ADHD Self-Report Scale (ASRS v1.1)")
    st.markdown("For adults (18+). Rate yourself over the **past 6 months**.")

    questions = [
        ("Part A - How often do you have trouble wrapping up the final details of a project, once the challenging parts have been done?", "A1"),
        ("Part A - How often do you have difficulty getting things in order when you have to do a task that requires organisation?", "A2"),
        ("Part A - How often do you have problems remembering appointments or obligations?", "A3"),
        ("Part A - When you have a task that requires a lot of thought, how often do you avoid or delay getting started?", "A4"),
        ("Part A - How often do you fidget or squirm with your hands or feet when you have to sit down for a long time?", "A5"),
        ("Part A - How often do you feel overly active and compelled to do things, like you were driven by a motor?", "A6"),
        ("Part B - How often do you make careless mistakes when you have to work on a boring or difficult project?", "B1"),
        ("Part B - How often do you have difficulty keeping your attention when you are doing boring or repetitive work?", "B2"),
        ("Part B - How often do you have difficulty concentrating on what people say to you, even when they are speaking to you directly?", "B3"),
        ("Part B - How often do you misplace or have difficulty finding things at home or at work?", "B4"),
        ("Part B - How often are you distracted by activity or noise around you?", "B5"),
        ("Part B - How often do you leave your seat in meetings or other situations in which you are expected to remain seated?", "B6"),
        ("Part B - How often do you feel restless or fidgety?", "B7"),
        ("Part B - How often do you have difficulty unwinding and relaxing when you have time to yourself?", "B8"),
        ("Part B - How often do you find yourself talking too much when you are in social situations?", "B9"),
        ("Part B - When you're in a conversation, how often do you find yourself finishing the sentences of the people you are talking to, before they can finish them themselves?", "B10"),
        ("Part B - How often do you have difficulty waiting your turn in situations when turn taking is required?", "B11"),
        ("Part B - How often do you interrupt others when they are busy?", "B12"),
    ]

    options = ["Never", "Rarely", "Sometimes", "Often", "Very Often"]
    score_map = {opt: i for i, opt in enumerate(options)}

    answers = {}
    with st.form("asrs_form"):
        for q_text, q_id in questions:
            answers[q_id] = st.radio(
                q_text,
                options,
                index=None,
                key=f"asrs_{q_id}",
                horizontal=True
            )
        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    part_a_items = ["A1","A2","A3","A4","A5","A6"]
    part_a_scores = [score_map[answers[a]] for a in part_a_items if answers[a] is not None]
    if len(part_a_scores) != 6:
        st.error("Please answer all Part A questions (first 6).")
        return

    pos_count = sum(1 for s in part_a_scores if s >= 3)
    if pos_count >= 4:
        prediction = "High likelihood of ADHD. Further clinical evaluation is recommended."
    elif pos_count == 3:
        prediction = "Moderate likelihood. Consider discussing with a healthcare provider."
    else:
        prediction = "Low likelihood of ADHD based on this screening."

    total_part_a = sum(part_a_scores)

    part_b_keys = ["B1","B2","B3","B4","B5","B6","B7","B8","B9","B10","B11","B12"]
    part_b_scores = [score_map[answers[b]] for b in part_b_keys if answers[b] is not None]
    total_part_b = sum(part_b_scores) if len(part_b_scores) == 12 else "incomplete"

    st.subheader("Results")
    st.write(f"**Part A total score** (0-24): {total_part_a}")
    st.write(f"**Number of Part A items scored Often/Very Often (≥3)**: {pos_count} / 6")
    st.write(f"**Prediction**: {prediction}")
    st.write(f"**Part B total score** (for additional info): {total_part_b}")
    st.info("This is a screening tool only. A diagnosis requires a comprehensive evaluation by a qualified professional.")


# Child ADHD Rating Scale-IV (Parent/Teacher)
def child_adhd_questionnaire():
    st.header("ADHD Rating Scale-IV (Parent/Teacher)")
    st.markdown("For parents/teachers of children/adolescents (5‑18 years). Rate behavior over the **past 6 months**.")

    items = [
        "Fails to give close attention to details or makes careless mistakes in schoolwork.",
        "Fidgets with hands or feet or squirms in seat.",
        "Has difficulty sustaining attention in tasks or play activities.",
        "Leaves seat in classroom or in other situations in which remaining seated is expected.",
        "Does not seem to listen when spoken to directly.",
        "Runs about or climbs excessively in situations in which it is inappropriate.",
        "Does not follow through on instructions and fails to finish work.",
        "Has difficulty playing or engaging in leisure activities quietly.",
        "Has difficulty organizing tasks and activities.",
        "Is 'on the go' or acts as if 'driven by a motor'.",
        "Avoids tasks (eg, schoolwork, homework) that require sustained mental effort.",
        "Talks excessively.",
        "Loses things necessary for tasks or activities.",
        "Blurts out answers before questions have been completed.",
        "Is easily distracted.",
        "Has difficulty awaiting turn.",
        "Is forgetful in daily activities.",
        "Interrupts or intrudes on others.",
    ]

    ia_indices = [0,2,4,6,8,10,12,14,16]
    hi_indices = [1,3,5,7,9,11,13,15,17]

    options = ["Never or Rarely", "Sometimes", "Often", "Very Often"]
    score_map = {opt: i for i, opt in enumerate(options)}

    answers = [None] * 18
    with st.form("child_form"):
        col1, col2 = st.columns(2)
        for idx, q in enumerate(items):
            with col1 if idx % 2 == 0 else col2:
                answers[idx] = st.radio(
                    f"{idx+1}. {q}",
                    options,
                    index=None,
                    key=f"child_{idx}",
                    horizontal=True
                )
        st.markdown("**Demographics (for scoring reference)**")
        gender = st.selectbox("Child's gender", ["Female", "Male"])
        age = st.number_input("Child's age (years)", min_value=5, max_value=18, step=1, value=8)
        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    try:
        scores = [score_map[a] for a in answers if a is not None]
        if len(scores) != 18:
            st.error("Please answer all 18 questions.")
            return
    except:
        st.error("Please answer all questions.")
        return

    ia_raw = sum(scores[i] for i in ia_indices)
    hi_raw = sum(scores[i] for i in hi_indices)
    total_raw = ia_raw + hi_raw

    ia_symptom_count = sum(1 for i in ia_indices if scores[i] >= 2)
    hi_symptom_count = sum(1 for i in hi_indices if scores[i] >= 2)

    if ia_symptom_count >= 6 and hi_symptom_count >= 6:
        adhd_prediction = "Positive screen for **ADHD Combined Presentation**."
    elif ia_symptom_count >= 6:
        adhd_prediction = "Positive screen for **ADHD Predominantly Inattentive Presentation**."
    elif hi_symptom_count >= 6:
        adhd_prediction = "Positive screen for **ADHD Predominantly Hyperactive-Impulsive Presentation**."
    else:
        adhd_prediction = "Screening **negative** for ADHD based on symptom counts."

    st.subheader("Results")
    st.write(f"**Inattention raw score** (0‑27): {ia_raw}")
    st.write(f"**Hyperactivity-Impulsivity raw score** (0‑27): {hi_raw}")
    st.write(f"**Total raw score** (0‑54): {total_raw}")
    st.write(f"**Number of inattention symptoms** (Often/Very Often): {ia_symptom_count} / 9")
    st.write(f"**Number of hyperactivity-impulsivity symptoms** (Often/Very Often): {hi_symptom_count} / 9")
    st.write(f"**Prediction**: {adhd_prediction}")
    st.info(
        f"Full clinical interpretation uses age‑ and gender‑specific percentiles. "
        f"For a {gender.lower()} aged {age}, a healthcare provider would compare raw scores to normative data."
    )


# Bipolar Mood Disorder Questionnaire (MDQ)

def bipolar_mdq_questionnaire():
    st.header("Mood Disorder Questionnaire (MDQ)")
    st.markdown("Screens for **bipolar spectrum disorder**. Answer about any period in your life when you were **not your usual self**.")

    symptom_items = [
        "you felt so good or so hyper that other people thought you were not your normal self or you were so hyper that you got into trouble?",
        "you were so irritable that you shouted at people or started fights or arguments?",
        "you felt much more self-confident than usual?",
        "you got much less sleep than usual and found you didn't really miss it?",
        "you were much more talkative or spoke faster than usual?",
        "thoughts raced through your head or you couldn't slow your mind down?",
        "you were so easily distracted by things around you that you had trouble concentrating or staying on track?",
        "you had much more energy than usual?",
        "you were much more active or did many more things than usual?",
        "you were much more social or outgoing than usual, for example, you telephoned friends in the middle of the night?",
        "you were much more interested in sex than usual?",
        "you did things that were unusual for you or that other people might have thought were excessive, foolish, or risky?",
        "spending money got you or your family into trouble?"
    ]

    answers = {}

    with st.form("mdq_form"):
        st.subheader("Symptoms (check 'Yes' or 'No')")
        for i, desc in enumerate(symptom_items, start=1):
            answers[f"q{i}"] = st.radio(
                f"{i}. {desc}",
                ["No", "Yes"],
                index=0,
                key=f"mdq_{i}",
                horizontal=True
            )

        st.subheader("Follow‑up questions")
        answers["q14"] = st.radio(
            "If you checked YES to more than one of the above, have several of these ever happened during the same period of time?",
            ["No", "Yes"], index=0, key="mdq_14", horizontal=True
        )
        answers["q15"] = st.radio(
            "How much of a problem did any of these cause you — like being unable to work; having family, money, or legal troubles; getting into arguments or fights?",
            ["No problem", "Minor problem", "Moderate problem", "Serious problem"],
            index=0, key="mdq_15", horizontal=True
        )
        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    symptom_scores = [1 if answers[f"q{i}"] == "Yes" else 0 for i in range(1, 14)]
    raw_total = sum(symptom_scores)
    percent_endorsed = (raw_total / 13) * 100

    same_period = (answers["q14"] == "Yes")
    problem_level = answers["q15"]
    problem_score = ["No problem", "Minor problem", "Moderate problem", "Serious problem"].index(problem_level)
    moderate_serious = problem_score >= 2

    positive_screen = (raw_total >= 7) and same_period and moderate_serious

    # Subscales
    pos_act_items = [3,4,8,9]
    neg_act_items = [1,2,6,7,12,13]
    pos_act_raw = sum(symptom_scores[i-1] for i in pos_act_items)
    neg_act_raw = sum(symptom_scores[i-1] for i in neg_act_items)
    pos_act_percent = (pos_act_raw / 4) * 100
    neg_act_percent = (neg_act_raw / 6) * 100

    def get_percentile(raw, subscale_name):
        mapping_pos = {0:5, 1:15, 2:35, 3:60, 4:85}
        mapping_neg = {0:5, 1:20, 2:40, 3:65, 4:85, 5:95, 6:99}
        if subscale_name == "Positive Activation":
            return mapping_pos.get(raw, 99)
        else:
            return mapping_neg.get(raw, 99)

    pos_perc = get_percentile(pos_act_raw, "Positive Activation")
    neg_perc = get_percentile(neg_act_raw, "Negative Activation")

    total_df = pd.DataFrame({"Total score (max 13)": [raw_total]})
    subscale_df = pd.DataFrame({
        "Positive Activation": [pos_act_percent],
        "Negative Activation": [neg_act_percent]
    })

    st.subheader("Results")
    st.write(f"**Raw total score (Q1‑13)**: {raw_total} / 13")
    st.write(f"**Percentage of symptoms endorsed**: {percent_endorsed:.1f}%")
    st.write(f"**Symptoms occurred in same time period?** {'Yes' if same_period else 'No'}")
    st.write(f"**Problem severity**: {problem_level}")

    if positive_screen:
        st.error("**Positive screen for bipolar spectrum disorder.** Consider further clinical evaluation.")
    else:
        st.success("**Negative screen** based on MDQ criteria. However, if symptoms are still concerning, consult a professional.")

    st.markdown("---")
    st.subheader("Subscale Scores (Positive / Negative Activation)")
    st.write(f"**Positive Activation** (items 3,4,8,9): {pos_act_raw} / 4 ({pos_act_percent:.0f}%) – percentile vs. clinical outpatients: **{pos_perc}th**")
    st.write(f"**Negative Activation** (items 1,2,6,7,12,13): {neg_act_raw} / 6 ({neg_act_percent:.0f}%) – percentile vs. clinical outpatients: **{neg_perc}th**")
    st.info("Higher Positive Activation scores suggest elevated energy/activity, grandiosity, and decreased need for sleep – strongly associated with bipolar disorder. Higher Negative Activation indicates irritability, racing thoughts, and distractibility.")

    col1, col2 = st.columns(2)
    with col1:
        st.bar_chart(total_df, use_container_width=True)
    with col2:
        st.bar_chart(subscale_df, use_container_width=True)
    st.caption("Reference: Hirschfeld et al. (2000); Carpenter et al. (2020)")


# Full Psychiatric Diagnostic Screening Questionnaire (PDSQ)

def full_pdsq_questionnaire():
    st.header("Psychiatric Diagnostic Screening Questionnaire (PDSQ)")
    st.markdown("""
    **Instructions:** Answer these questions about **the past 2 weeks**.
    Select **Yes** or **No** for each question.
    """)

    # Define all questions with their IDs and Sections
    pdsq_data = [
        # Depression (1-21)
        ("1", "did you feel sad or depressed?", "Depression"),
        ("2", "did you feel sad or depressed for most of the day, nearly every day?", "Depression"),
        ("3", "did you get less joy or pleasure from almost all of the things you normally enjoy?", "Depression"),
        ("4", "were you less interested in almost all of the activities you are usually interested in?", "Depression"),
        ("5", "was your appetite significantly smaller then usual nearly every day?", "Depression"),
        ("6", "was your appetite significantly greater then usual nearly every day?", "Depression"),
        ("7", "did you sleep at least 1 to 2 hours less than usual nearly every day?", "Depression"),
        ("8", "did you sleep at least 1 to 2 hours more than usual nearly every day?", "Depression"),
        ("9", "did you feel very jumpy and physically restless, and have a lot of trouble sitting calmly in a chair, nearly every day?", "Depression"),
        ("10", "did you feel tired out nearly every day?", "Depression"),
        ("11", "did you frequently feel guilty about things you have done?", "Depression"),
        ("12", "did you put yourself down and have negative thoughts about yourself nearly every day?", "Depression"),
        ("13", "did you feel like a failure nearly every day?", "Depression"),
        ("14", "did you have problems concentrating nearly every day?", "Depression"),
        ("15", "was decision making more difficult than normal nearly every day?", "Depression"),
        ("16", "did you frequently think of dying in passive ways like going to sleep and not waking up?", "Depression"),
        ("17", "did you wish you were dead?", "Depression"),
        ("18", "did you think you were better off dead?", "Depression"),
        ("19", "did you have thoughts of suicide, even thought you would not really do it?", "Depression"),
        ("20", "did you seriously consider taking your life?", "Depression"),
        ("21", "did you think about a specific way to take your life?", "Depression"),
        
        # PTSD (22-36) - Note: 22 & 23 are "Have you ever", 24-36 are "Past 2 weeks"
        ("22", "Have you ever experienced a traumatic event such as combat, rape, assault, sexual abuse, or any other extremely upsetting event?", "PTSD (History)"),
        ("23", "Have you ever witnessed a traumatic event such as rape, assault, someone dying in an accident, or any other extremely upsetting incident?", "PTSD (History)"),
        ("24", "did thoughts about a traumatic event frequently pop into your mind?", "PTSD (Symptoms)"),
        ("25", "did you frequently get upset because you were thinking about a traumatic event?", "PTSD (Symptoms)"),
        ("26", "were you frequently bothered by memories or dreams of a traumatic event?", "PTSD (Symptoms)"),
        ("27", "did reminders of a traumatic event cause you to feel intense distress?", "PTSD (Symptoms)"),
        ("28", "did you try to block out thoughts or feelings related to a traumatic event?", "PTSD (Symptoms)"),
        ("29", "did you try to avoid activities, places, or people that reminded you of a traumatic event?", "PTSD (Symptoms)"),
        ("30", "did you have flashbacks, where it felt like you were reliving a traumatic event?", "PTSD (Symptoms)"),
        ("31", "did reminders of a traumatic event make you shake, break out into a sweat, or have a racing heart?", "PTSD (Symptoms)"),
        ("32", "did you feel distant and cutoff from other people because of having experienced a traumatic event?", "PTSD (Symptoms)"),
        ("33", "did you feel emotionally numb because of having experienced a traumatic event?", "PTSD (Symptoms)"),
        ("34", "did you give up on goals for the future because of having experienced a traumatic event?", "PTSD (Symptoms)"),
        ("35", "did you keep your guard up because of having experienced a traumatic event?", "PTSD (Symptoms)"),
        ("36", "were you jumpy and easily startled because of having experienced a traumatic event?", "PTSD (Symptoms)"),

        # Eating Disorder (37-46)
        ("37", "did you often go on eating binges (eating a very large amount of food very quickly over a short period of time)?", "Eating Disorder"),
        ("38", "did you often feel you could not control how much you were eating during an eating binge?", "Eating Disorder"),
        ("39", "did you go on eating binges during which you ate so much that you felt uncomfortably full?", "Eating Disorder"),
        ("40", "did you go on eating binges during which you ate a large amount of food even when you didn't feel hungry?", "Eating Disorder"),
        ("41", "did you eat alone during an eating binge because you were embarrassed by how much you were eating?", "Eating Disorder"),
        ("42", "did you go on eating binges and then feel disgusted with yourself afterwards?", "Eating Disorder"),
        ("43", "were you very upset with yourself because you were going on eating binges?", "Eating Disorder"),
        ("44", "to prevent gaining weight from an eating binge did you go on strict diets or exercise excessively?", "Eating Disorder"),
        ("45", "to prevent weight gain from an eating binge did you force yourself to vomit or use laxatives or water pills?", "Eating Disorder"),
        ("46", "was your weight, or the shape of your body, one of the most important things that affected your opinion of yourself?", "Eating Disorder"),

        # OCD (47-53)
        ("47", "did you worry obsessively about dirt, germs, or chemicals?", "OCD"),
        ("48", "did you worry obsessively that something bad would happen because you forgot to do something important – like locking the door, turning off the stove, or pulling out the electrical cords of appliances?", "OCD"),
        ("49", "were there things you felt compelled to do over and over (for at least ½ hour per day) that you could not stop doing when you tried?", "OCD"),
        ("50", "were there things you felt compelled to do over and over even though they interfered with getting other things done?", "OCD"),
        ("51", "did you wash and clean yourself or things around you obsessively and excessively?", "OCD"),
        ("52", "did you obsessively and excessively check things or repeat actions over and over again?", "OCD"),
        ("53", "did you count things obsessively and excessively?", "OCD"),

        # Panic Disorder (54-61)
        ("54", "did you get very scared because your heart was beating fast?", "Panic Disorder"),
        ("55", "did you get very scared because you were short of breath?", "Panic Disorder"),
        ("56", "did you get very scared because you were feeling shaky or faint?", "Panic Disorder"),
        ("57", "did you get sudden attacks of intense anxiety or fear that came on from out of the blue, for no reason at all?", "Panic Disorder"),
        ("58", "did you get sudden attacks of very intense anxiety or fear during which you thought something terrible might happen, such as your dying, going crazy; or losing control?", "Panic Disorder"),
        ("59", "did you have sudden, unexpected attacks of anxiety during which you had three or more of the following symptoms: heart racing or pounding, sweating, shakiness, shortness of breath, nausea, dizziness, or feeling faint?", "Panic Disorder"),
        ("60", "did you worry a lot about having unexpected anxiety attacks?", "Panic Disorder"),
        ("61", "did you have anxiety attacks that caused you to avoid certain situations or to change your behavior or normal routine?", "Panic Disorder"),

        # Psychosis (62-67)
        ("62", "did things happen that you knew were true, but that other people told you were your imagination?", "Psychosis"),
        ("63", "were you convinced that other people were watching you, talking about you, or spying on you?", "Psychosis"),
        ("64", "did you think that you were in danger because someone was plotting to hurt you?", "Psychosis"),
        ("65", "did you think that you had special powers other people didn't have?", "Psychosis"),
        ("66", "did you think that some outside force or power was controlling you body or mind?", "Psychosis"),
        ("67", "did you hear voices that other people didn't hear, or see things that other people didn't see?", "Psychosis"),

        # Agoraphobia (68-71 + 69a-h)
        ("68", "did you regularly avoid any situations because you were afraid they’d cause you to have an anxiety attack?", "Agoraphobia"),
        ("69a", "going outside far away from home", "Agoraphobia"),
        ("69b", "being in crowded places", "Agoraphobia"),
        ("69c", "standing in long lines", "Agoraphobia"),
        ("69d", "being on a bridge or in a tunnel", "Agoraphobia"),
        ("69e", "traveling in a bus, train, or plane", "Agoraphobia"),
        ("69f", "driving or riding in a car", "Agoraphobia"),
        ("69g", "being home alone", "Agoraphobia"),
        ("69h", "being in wide-open spaces (like a park)", "Agoraphobia"),
        ("70", "did you almost always get very anxious as soon as you were in any of the above situations?", "Agoraphobia"),
        ("71", "did you avoid any of the above situations because they made you feel anxious or fearful?", "Agoraphobia"),

        # Social Phobia (72-79 + 77a-h)
        ("72", "did you worry a lot about embarrassing yourself in front of others?", "Social Phobia"),
        ("73", "did you worry a lot that you might do something to make people think that you were stupid or foolish?", "Social Phobia"),
        ("74", "did you feel very nervous in situations where people might pay attention to you?", "Social Phobia"),
        ("75", "were you extremely nervous in social situations?", "Social Phobia"),
        ("76", "did you regularly avoid any situations because you were afraid you’d do or say something to embarrass yourself?", "Social Phobia"),
        ("77a", "public speaking", "Social Phobia"),
        ("77b", "eating in front of other people", "Social Phobia"),
        ("77c", "using public restrooms", "Social Phobia"),
        ("77d", "writing in front of others", "Social Phobia"),
        ("77e", "saying something stupid when you were with a group of people", "Social Phobia"),
        ("77f", "asking a question when in a group of people", "Social Phobia"),
        ("77g", "business meetings", "Social Phobia"),
        ("77h", "parties or other social gatherings", "Social Phobia"),
        ("78", "did you almost always get very anxious as soon as you were in any of the above situations?", "Social Phobia"),
        ("79", "did you avoid any of the above situations because they made you feel anxious or fearful?", "Social Phobia"),

        # Alcohol Use (80-85)
        ("80", "did you think that you were drinking too much?", "Alcohol Use"),
        ("81", "did anyone in your family think or say that you were drinking too much, or that you had an alcohol problem?", "Alcohol Use"),
        ("82", "did friends, a doctor, or anyone else think or say that you were drinking too much?", "Alcohol Use"),
        ("83", "did you think about cutting down or limiting your drinking?", "Alcohol Use"),
        ("84", "did you think that you had an alcohol problem?", "Alcohol Use"),
        ("85", "because of your drinking did you have problems in your marriage; at your job; with your friends or family; doing household chores; or in any other important area of your life?", "Alcohol Use"),

        # Drug Use (86-91)
        ("86", "did you think that you were using drugs too much?", "Drug Use"),
        ("87", "did anyone in your family think or say that you were using drugs too much, or that you had a drug problem?", "Drug Use"),
        ("88", "did friends, a doctor, or anyone else think or say that you were using drugs too much?", "Drug Use"),
        ("89", "did you think about cutting down or limiting your drug use?", "Drug Use"),
        ("90", "did you think that you had a drug problem?", "Drug Use"),
        ("91", "because of your drug use did you have problems in your marriage; at your job; with your friends or family; doing household chores; or in any other important area of your life?", "Drug Use"),

        # GAD (92-101)
        ("92", "were you a nervous person on most days?", "Generalized Anxiety Disorder"),
        ("93", "did you worry a lot that bad things might happen to you or someone close to you?", "Generalized Anxiety Disorder"),
        ("94", "did you worry about things that other people said you shouldn’t worry about?", "Generalized Anxiety Disorder"),
        ("95", "were you worried or anxious about a number of things in your daily life on most days?", "Generalized Anxiety Disorder"),
        ("96", "did you often feel restless or on edge because you were worrying?", "Generalized Anxiety Disorder"),
        ("97", "did you often have problems falling asleep because you were worrying about things?", "Generalized Anxiety Disorder"),
        ("98", "did you often feel tension in your muscles because of anxiety or stress?", "Generalized Anxiety Disorder"),
        ("99", "did you often have difficulty concentrating because your mind was on your worries?", "Generalized Anxiety Disorder"),
        ("100", "were you often snappy or irritable because you were worrying or feeling stressed out?", "Generalized Anxiety Disorder"),
        ("101", "was it hard for you to control or stop your worrying on most days?", "Generalized Anxiety Disorder"),

        # Somatization (102-106)
        ("102", "have you had a lot of stomach and intestinal problems such as nausea, vomiting, excessive gas, stomach bloating, or diarrhea?", "Somatization"),
        ("103", "have you been bothered by aches and pains in many different parts of your body?", "Somatization"),
        ("104", "Do you get sick more than most people?", "Somatization"),
        ("105", "Has your physical health been poor most of your life?", "Somatization"),
        ("106", "Are your doctors usually unable to find a physical cause for your physical symptoms?", "Somatization"),

        # Hypochondriasis (107-111)
        ("107", "did you often worry that you might have a serious physical illness?", "Hypochondriasis"),
        ("108", "was it hard to stop worrying that you have a serious physical illness?", "Hypochondriasis"),
        ("109", "did your doctor say you didn’t have a serious illness but it was still hard to stop thinking about it?", "Hypochondriasis"),
        ("110", "did you worry so much about having a serious illness that it interfered with your activities or it caused you problems?", "Hypochondriasis"),
        ("111", "did you visit the doctor a lot because you were worried that you had a serious physical illness?", "Hypochondriasis"),
    ]

    # Scoring Configuration based on Zimmerman & Mattia (2001)
    # Ranges are inclusive. 

    scoring_rules = {
        "Depression": {"range": (1, 21), "cutoff": 10},
        "PTSD (Symptoms)": {"range": (24, 36), "cutoff": 6},
        "Eating Disorder": {"range": (37, 46), "cutoff": 4},
        "OCD": {"range": (47, 53), "cutoff": 4},
        "Panic Disorder": {"range": (54, 61), "cutoff": 4},
        "Psychosis": {"range": (62, 67), "cutoff": 3},
        "Agoraphobia": {"range": ("68", "71"), "cutoff": 3}, # String range handling for sub-items
        "Social Phobia": {"range": ("72", "79"), "cutoff": 5}, # String range handling for sub-items
        "Alcohol Use": {"range": (80, 85), "cutoff": 2},
        "Drug Use": {"range": (86, 91), "cutoff": 2},
        "Generalized Anxiety Disorder": {"range": (92, 101), "cutoff": 6},
        "Somatization": {"range": (102, 106), "cutoff": 3},
        "Hypochondriasis": {"range": (107, 111), "cutoff": 3},
    }

    answers = {}
    current_section = None

    with st.form("pdsq_full_form"):
        for q_id, text, section in pdsq_data:
            if section != current_section:
                st.markdown(f"### {section}")
                current_section = section
            
            # For sub-questions like 69a, handle label nicely
            label = f"{q_id}. {text}" 
            if len(q_id) > 2 and q_id[2].isalpha(): # Heuristic for subitems like 69a
                label = f"{text}"
                st.markdown(f"**{q_id[0:2]}**.")
            
            answers[q_id] = st.radio(
                label,
                ["No", "Yes"],
                index=0,
                key=f"pdsq_{q_id}",
                horizontal=True,
                label_visibility="visible"
            )
        
        submitted = st.form_submit_button("Submit Analysis")

    if not submitted:
        return

    st.subheader("PDSQ Analysis Results")
    
    results = []

    # Calculate scores for each defined rule
    for disorder, rule in scoring_rules.items():
        score = 0
        count = 0
        
        # Extract IDs belonging to this disorder
      
        for q_id, _, section in pdsq_data:
            if section == disorder:
                if answers.get(q_id) == "Yes":
                    score += 1
                count += 1
        
        cutoff = rule['cutoff']
        is_positive = score >= cutoff
        
        result_str = "Positive" if is_positive else "Negative"
        results.append({
            "Disorder": disorder,
            "Score": f"{score}/{count}",
            "Cutoff": f"≥{cutoff}",
            "Result": result_str
        })

    df_results = pd.DataFrame(results)
    
    # Display dataframe
    st.dataframe(df_results, use_container_width=True)

    # Detailed Interpretation
    st.markdown("### Interpretation")
    for _, row in df_results.iterrows():
        disorder = row['Disorder']
        score = row['Score']
        result = row['Result']
        
        if result == "Positive":
            st.error(f"**{disorder}**: {score} (Screen Positive). You reported symptoms consistent with {disorder}.")
        else:
            st.success(f"**{disorder}**: {score} (Screen Negative).")

    st.info("Note: The PDSQ is a screening tool. Positive screens are not diagnoses. Please consult a mental health professional for a complete evaluation.")


# Other Psychosis Screening (Legacy from your code)

def psychosis_screening():
    st.header("Specific Psychosis Screening")
    st.markdown("Select the appropriate test based on age.")

    tool = st.radio(
        "Which test would you like to complete?",
        ["Prodromal Questionnaire – Brief (PQ‑B) – for adolescents & young adults (12–25 years)",
         "Psychiatric Diagnostic Screening Questionnaire (PDSQ) – Psychosis subscale only – for adults (18+)"]
    )

    if "PQ‑B" in tool:
        pqb_questionnaire()
    else:
        pdsq_psychosis_questionnaire()

def pqb_questionnaire():
    st.subheader("Prodromal Questionnaire – Brief Version (PQ‑B)")
    st.markdown("**Instructions:** Indicate whether you have had the following thoughts, feelings and experiences **in the past month** (do not include experiences under alcohol/drugs). If you answer YES, also rate how distressing the experience has been for you.")

    # PQ-B items 
    pqb_items = [
        "Do familiar surroundings sometimes seem strange, confusing, threatening or unreal to you?",
        "Have you heard unusual sounds like banging, clicking, hissing, clapping or ringing in your ears?",
        "Do things that you see appear different from the way they usually do (brighter or duller, larger or smaller, or changed in some other way)?",
        "Have you had experiences with telepathy, psychic forces, or fortune telling?",
        "Have you felt that you are not in control of your own ideas or thoughts?",
        "Do you have difficulty getting your point across, because you ramble or go off the track a lot when you talk?",
        "Do you have strong feelings or beliefs about being unusually gifted or talented in some way?",
        "Do you feel that other people are watching you or talking about you?",
        "Do you sometimes get strange feelings on or just beneath your skin, like bugs crawling?",
        "Do you sometimes feel suddenly distracted by distant sounds that you are not normally aware of?",
        "Do you find that you are not interested in talking or getting together with your friends?",
        "Have you had the sense that some person or force is around you, even though you could not see anyone?",
        "Do you ever feel that people might be intending to harm you?",
        "Do you worry at times that something may be wrong with your mind?",
        "Have you ever felt that you don't exist, the world does not exist, or that you are dead?",
        "Have you been confused at times whether something you experienced was real or imaginary?",
        "Do you hold beliefs that other people would find unusual or bizarre?",
        "Do you feel that parts of your body have changed in some way, or that parts of your body are working differently?",
        "Do you ever think of yourself as a famous or particularly important person?",
        "Are your thoughts sometimes so strong that you can almost hear them?",
        "Do you find yourself feeling mistrustful or suspicious of other people?",
        "Have you seen unusual things like flashes, flames, blinding light, or geometric figures?",
        "Have you seen things that other people can't see or don't seem to see?",
        "Do people sometimes find it hard to understand what you are saying?",
        "Do you find it difficult to handle your responsibilities, like work, school or chores?"
    ]

    distress_options = ["Strongly disagree", "Disagree", "Neutral", "Agree", "Strongly agree"]
    distress_map = {opt: i+1 for i, opt in enumerate(distress_options)}  # 1..5

    responses = []

    with st.form("pqb_form"):
        for idx, item in enumerate(pqb_items):
            st.markdown(f"**{idx+1}. {item}**")
            col1, col2 = st.columns([1, 2])
            with col1:
                yes_no = st.radio("", ["No", "Yes"], key=f"pqb_{idx}_yn", horizontal=True, label_visibility="collapsed")
            with col2:
                distress = st.selectbox("If YES, how distressing?", distress_options, key=f"pqb_{idx}_dist", index=None, label_visibility="collapsed")
            responses.append((yes_no, distress))
        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    # Scoring
    yes_count = 0
    distress_sum = 0
    distress_items = 0
    for yes_no, dist in responses:
        if yes_no == "Yes":
            yes_count += 1
            if dist is not None and dist in distress_map:
                distress_sum += distress_map[dist]
                distress_items += 1
    avg_distress = distress_sum / distress_items if distress_items > 0 else 0

    # Typical PQ-B cutoffs: total YES >= 6 or distress average >= 3 (often used)
    positive_screen = (yes_count >= 6) or (avg_distress >= 3)

    st.subheader("PQ‑B Results")
    st.write(f"**Number of symptoms endorsed (YES)**: {yes_count} / 25")
    st.write(f"**Average distress rating** (1‑5): {avg_distress:.1f} (based on {distress_items} endorsed items)")
    if positive_screen:
        st.error("**Positive screen for prodromal/attenuated psychosis symptoms.** Consider referral for a comprehensive assessment (e.g., CAARMS or SIPS).")
    else:
        st.success("**Negative screen** for prodromal symptoms. If concerns persist, re‑screen in 3‑6 months or consult a professional.")
    st.info("Note: The PQ‑B is a first‑step screener. A positive result does not diagnose a psychotic disorder but indicates need for further evaluation.")


def pdsq_psychosis_questionnaire():
    st.subheader("Psychiatric Diagnostic Screening Questionnaire (PDSQ) – Psychosis Subscale")
    st.markdown("**Instructions:** Answer these questions about **the past 2 weeks** with Yes or No.")

    # Psychosis items (from your PDF: items 62-67)
    pdsq_items = [
        "Did things happen that you knew were true, but that other people told you were your imagination?",
        "Were you convinced that other people were watching you, talking about you, or spying on you?",
        "Did you think that you were in danger because someone was plotting to hurt you?",
        "Did you think that you had special powers other people didn't have?",
        "Did you think that some outside force or power was controlling your body or mind?",
        "Did you hear voices that other people didn't hear, or see things that other people didn't see?"
    ]

    answers = []
    with st.form("pdsq_form"):
        for idx, item in enumerate(pdsq_items):
            ans = st.radio(f"{idx+1}. {item}", ["No", "Yes"], key=f"pdsq_{idx}", horizontal=True)
            answers.append(ans)
        submitted = st.form_submit_button("Submit")

    if not submitted:
        return

    # Scoring: Yes = 1, No = 0
    raw_score = sum(1 for a in answers if a == "Yes")
    # Suggested cutoff for psychosis subscale (from literature) is 3 or more
    positive_screen = raw_score >= 3

    st.subheader("PDSQ Psychosis Subscale Results")
    st.write(f"**Raw total score** (0‑6): {raw_score}")
    if positive_screen:
        st.error("**Positive screen for possible psychotic symptoms.** Further clinical evaluation (e.g., structured interview) is strongly recommended.")
    else:
        st.success("**Negative screen** for psychosis. If symptoms persist or worsen, re‑evaluate.")
    st.info("The PDSQ psychosis subscale is a brief screener. A positive result requires follow‑up to rule out primary psychotic disorders, substance‑induced states, or other conditions.")


# MAIN APP
def main():
    st.set_page_config(page_title="Disorder Prediction Platform", layout="wide")
    st.title(" Disorder Prediction Platform")

    st.markdown("""
    **Screening tools for:**  
    - ADHD (adults & children)  
    - Bipolar Disorder (MDQ)  
    - Psychosis (PQ‑B for adolescents/young adults; PDSQ for adults)
    - Full PDSQ (Psychiatric Diagnostic Screening Questionnaire)

    Select a test below. Results are **not a diagnosis** – always consult a healthcare professional.
    """)

    test_choice = st.radio(
        "Choose a screening test:",
        ["Adult ADHD (ASRS v1.1)",
         "Child ADHD (ADHD-RS-IV parent/teacher)",
         "Bipolar Disorder (MDQ)",
         "Full PDSQ (Psychiatric Diagnostic Screening Questionnaire)",
         "Psychosis Screening (PQ‑B / PDSQ subscale)"]
    )

    if test_choice == "Adult ADHD (ASRS v1.1)":
        adult_adhd_questionnaire()
    elif test_choice == "Child ADHD (ADHD-RS-IV parent/teacher)":
        child_adhd_questionnaire()
    elif test_choice == "Bipolar Disorder (MDQ)":
        bipolar_mdq_questionnaire()
    elif test_choice == "Full PDSQ (Psychiatric Diagnostic Screening Questionnaire)":
        full_pdsq_questionnaire()
    else:
        psychosis_screening()

    st.markdown("---")


if __name__ == "__main__":
    main()