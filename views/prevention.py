import streamlit as st

def show():
    # Custom CSS for this page
    st.markdown("""
    <style>
    .prevention-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .prevention-header h1 {
        color: white !important;
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    
    .prevention-header p {
        font-size: 1.1rem;
        opacity: 0.95;
        margin: 0;
    }
    
    .category-section {
        background: white;
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #667eea;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .category-section:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 35px rgba(0, 0, 0, 0.15);
    }
    
    .category-title {
        color: #667eea;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .category-description {
        color: #666;
        font-size: 1rem;
        line-height: 1.6;
        margin-bottom: 1.5rem;
        padding: 1rem;
        background: #f8f9fa;
        border-radius: 10px;
    }
    
    .prevention-card {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
        border-left: 4px solid #667eea;
        transition: all 0.3s ease;
    }
    
    .prevention-card:hover {
        transform: translateX(10px);
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.2);
    }
    
    .prevention-card h4 {
        color: #333;
        font-size: 1.3rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .prevention-card p {
        color: #555;
        font-size: 0.95rem;
        line-height: 1.6;
        margin-bottom: 0.5rem;
    }
    
    .prevention-card ul {
        color: #555;
        font-size: 0.9rem;
        line-height: 1.8;
        padding-left: 1.5rem;
        margin: 0.5rem 0;
    }
    
    .severity-indicator {
        display: inline-block;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    .severity-mild {
        background: #d4edda;
        color: #155724;
    }
    
    .severity-moderate {
        background: #fff3cd;
        color: #856404;
    }
    
    .severity-severe {
        background: #f8d7da;
        color: #721c24;
    }
    
    .tips-box {
        background: #fff;
        border: 2px dashed #667eea;
        border-radius: 15px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    
    .tips-box h5 {
        color: #667eea;
        font-weight: 600;
        margin-bottom: 0.8rem;
    }
    
    .icon-large {
        font-size: 2rem;
    }
    
    .divider {
        height: 3px;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        margin: 3rem 0;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
    <div class="prevention-header">
        <h1>🛡️ Depression Prevention Strategies</h1>
        <p>Evidence-based approaches to protect and improve your mental health</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Category 1: Emotional & Motivational Symptoms (Questions 1-3)
    st.markdown("""
    <div class="category-section">
        <div class="category-title">
            <span class="icon-large">💚</span>
            <span>Category 1: Emotional Well-being & Sleep Health</span>
        </div>
        <div class="severity-indicator severity-mild">For: Loss of Interest, Hopelessness, Sleep Problems</div>
        <div class="category-description">
            These symptoms affect your emotional state and sleep patterns. Early intervention can prevent them from worsening and improve your overall quality of life.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Prevention strategies for Category 1
    category1_strategies = [
        {
            "icon": "🌅",
            "title": "Establish a Consistent Sleep Routine",
            "description": "Quality sleep is foundational for mental health and emotional regulation.",
            "tips": [
                "Go to bed and wake up at the same time every day, even on weekends",
                "Create a relaxing bedtime routine (warm bath, reading, gentle stretching)",
                "Keep your bedroom cool (60-67°F), dark, and quiet",
                "Avoid screens 1-2 hours before bedtime (blue light disrupts melatonin)",
                "Limit caffeine after 2 PM and avoid alcohol before sleep",
                "Use your bed only for sleep and intimacy, not work or TV"
            ],
            "why": "Poor sleep increases depression risk by 3-4 times. Regular sleep stabilizes mood-regulating neurotransmitters like serotonin and dopamine."
        },
        {
            "icon": "🎯",
            "title": "Engage in Meaningful Activities",
            "description": "Combat anhedonia (loss of pleasure) by reconnecting with activities that once brought joy.",
            "tips": [
                "Schedule at least one enjoyable activity daily (hobby, creative work, nature walk)",
                "Break large tasks into smaller, manageable steps to avoid overwhelm",
                "Try new experiences to stimulate dopamine production (cooking class, art, music)",
                "Volunteer or help others—altruism boosts mood and sense of purpose",
                "Set small, achievable goals and celebrate completing them",
                "Join groups or clubs aligned with your interests for social engagement"
            ],
            "why": "Behavioral activation therapy shows that engaging in positive activities can break the cycle of withdrawal and hopelessness, even when motivation is low."
        },
        {
            "icon": "🌞",
            "title": "Light Therapy & Sunlight Exposure",
            "description": "Natural and bright light regulate circadian rhythms and boost mood.",
            "tips": [
                "Get 15-30 minutes of morning sunlight within 1 hour of waking",
                "Keep curtains open during the day to maximize natural light",
                "Consider a light therapy box (10,000 lux) for 20-30 minutes each morning",
                "Take outdoor breaks, especially during lunch hours",
                "Position your workspace near windows when possible",
                "If seasonal depression is a concern, start light therapy in early fall"
            ],
            "why": "Sunlight increases serotonin production and regulates melatonin, directly improving mood and sleep. Light therapy is as effective as antidepressants for seasonal depression."
        }
    ]
    
    for strategy in category1_strategies:
        st.markdown(f"""
        <div class="prevention-card">
            <h4><span>{strategy['icon']}</span> {strategy['title']}</h4>
            <p><strong>{strategy['description']}</strong></p>
            <ul>
                {"".join([f"<li>{tip}</li>" for tip in strategy['tips']])}
            </ul>
            <div class="tips-box">
                <h5>💡 Why This Works:</h5>
                <p>{strategy['why']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Category 2: Physical & Cognitive Symptoms (Questions 4-6)
    st.markdown("""
    <div class="category-section">
        <div class="category-title">
            <span class="icon-large">💪</span>
            <span>Category 2: Physical Energy & Self-Worth</span>
        </div>
        <div class="severity-indicator severity-moderate">For: Fatigue, Appetite Changes, Low Self-Esteem</div>
        <div class="category-description">
            These symptoms affect your physical energy, eating patterns, and self-perception. Addressing them requires both physical and psychological interventions.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    category2_strategies = [
        {
            "icon": "🏃‍♀️",
            "title": "Regular Physical Exercise",
            "description": "Exercise is one of the most powerful natural antidepressants available.",
            "tips": [
                "Aim for 150 minutes of moderate exercise per week (30 min × 5 days)",
                "Start small: even 10-minute walks provide mental health benefits",
                "Choose activities you enjoy: dancing, swimming, cycling, yoga, sports",
                "Exercise outdoors when possible for added mood benefits",
                "Morning exercise can boost energy levels throughout the day",
                "Strength training 2-3x/week builds confidence and releases endorphins",
                "Join group fitness classes for social connection and accountability"
            ],
            "why": "Exercise increases endorphins, BDNF (brain growth factor), and serotonin. Studies show it's as effective as medication for mild-moderate depression, with benefits lasting longer."
        },
        {
            "icon": "🥗",
            "title": "Nutritious Diet for Mental Health",
            "description": "Your gut-brain connection means food directly affects mood and energy.",
            "tips": [
                "Eat regular, balanced meals to stabilize blood sugar and energy",
                "Include omega-3 rich foods: fatty fish, walnuts, flaxseeds, chia seeds",
                "Eat complex carbs for steady energy: whole grains, oats, quinoa, sweet potatoes",
                "Boost tryptophan intake: turkey, eggs, cheese, nuts, seeds (produces serotonin)",
                "Add probiotic foods: yogurt, kefir, kimchi, sauerkraut (gut health = mental health)",
                "Increase B-vitamins: leafy greens, legumes, eggs (support neurotransmitter production)",
                "Stay hydrated—dehydration causes fatigue and brain fog",
                "Limit processed foods, sugar, and excessive caffeine"
            ],
            "why": "90% of serotonin is produced in the gut. Mediterranean diet studies show 30% lower depression rates due to anti-inflammatory effects and nutrient density."
        },
        {
            "icon": "🧠",
            "title": "Cognitive Restructuring & Self-Compassion",
            "description": "Challenge negative thought patterns and develop a kinder inner voice.",
            "tips": [
                "Identify negative self-talk: Write down harsh thoughts when they occur",
                "Challenge thoughts: Ask 'What evidence supports/contradicts this thought?'",
                "Reframe failures as learning opportunities, not character flaws",
                "Practice self-compassion: Treat yourself as you would a good friend",
                "Keep a gratitude journal: Write 3 things you're grateful for daily",
                "Celebrate small wins and acknowledge your efforts, not just outcomes",
                "Use positive affirmations: 'I am worthy,' 'I am doing my best'",
                "Seek therapy (CBT) to systematically restructure negative thought patterns"
            ],
            "why": "Cognitive-behavioral therapy (CBT) is proven to reduce depression by 50-75%. Changing thought patterns literally rewires neural pathways, breaking cycles of self-criticism and hopelessness."
        }
    ]
    
    for strategy in category2_strategies:
        st.markdown(f"""
        <div class="prevention-card">
            <h4><span>{strategy['icon']}</span> {strategy['title']}</h4>
            <p><strong>{strategy['description']}</strong></p>
            <ul>
                {"".join([f"<li>{tip}</li>" for tip in strategy['tips']])}
            </ul>
            <div class="tips-box">
                <h5>💡 Why This Works:</h5>
                <p>{strategy['why']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # Category 3: Severe Symptoms (Questions 7-9)
    st.markdown("""
    <div class="category-section">
        <div class="category-title">
            <span class="icon-large">🆘</span>
            <span>Category 3: Cognitive Function & Crisis Prevention</span>
        </div>
        <div class="severity-indicator severity-severe">For: Concentration Issues, Psychomotor Changes, Suicidal Thoughts</div>
        <div class="category-description">
            These are serious symptoms requiring immediate professional attention. The strategies below complement—but do not replace—professional mental health care.
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    category3_strategies = [
        {
            "icon": "🧘‍♂️",
            "title": "Mindfulness & Stress Management",
            "description": "Train your mind to focus, reduce rumination, and calm the nervous system.",
            "tips": [
                "Practice daily meditation: Start with 5 minutes, build to 20+ minutes",
                "Use mindfulness apps: Headspace, Calm, Insight Timer for guided sessions",
                "Try body scan meditation to reconnect with physical sensations",
                "Practice deep breathing: 4-7-8 technique (inhale 4, hold 7, exhale 8)",
                "Engage in yoga—combines movement, breathwork, and meditation",
                "Use grounding techniques during anxiety: 5-4-3-2-1 sensory awareness",
                "Create a 'worry time': Set aside 15 min/day to process concerns, then move on",
                "Progressive muscle relaxation: Tense and release muscle groups systematically"
            ],
            "why": "Mindfulness reduces activity in the default mode network (responsible for rumination) and increases gray matter in areas controlling emotion regulation. It's proven to reduce depression relapse by 50%."
        },
        {
            "icon": "🤝",
            "title": "Build Strong Social Support",
            "description": "Isolation worsens depression. Connection is protective and healing.",
            "tips": [
                "Share your feelings with trusted friends or family members regularly",
                "Join support groups (in-person or online) for depression or chronic conditions",
                "Schedule regular social activities, even when you don't feel like it",
                "Reconnect with old friends or colleagues—text, call, or meet for coffee",
                "Consider group therapy—shared experiences reduce shame and isolation",
                "Volunteer in your community—helping others improves self-worth",
                "Adopt or foster a pet—animals provide unconditional love and routine",
                "If relationships are toxic, set boundaries or seek healthier connections"
            ],
            "why": "Social isolation increases depression risk by 60-80%. Strong relationships release oxytocin, lower cortisol (stress hormone), and provide emotional buffers during difficult times."
        },
        {
            "icon": "🏥",
            "title": "Professional Mental Health Care",
            "description": "Severe symptoms require expert intervention. Help is available and effective.",
            "tips": [
                "See a psychiatrist for medication evaluation (antidepressants, mood stabilizers)",
                "Engage in evidence-based therapy: CBT, DBT, IPT, or psychodynamic therapy",
                "Consider intensive outpatient programs (IOP) for severe depression",
                "Explore newer treatments: TMS (Transcranial Magnetic Stimulation), ECT, ketamine therapy",
                "Create a safety plan with your therapist for suicidal thoughts",
                "Use crisis hotlines immediately if in danger: 988 (Suicide & Crisis Lifeline)",
                "Be honest with your provider about suicidal thoughts—it's their job to help",
                "Involve loved ones in treatment planning with your permission",
                "Track your symptoms using apps or journals to monitor progress",
                "Don't stop medication abruptly—work with your doctor to adjust safely"
            ],
            "why": "Professional treatment increases recovery rates to 70-80%. Medication balances brain chemistry, while therapy provides coping skills. Early intervention prevents progression to severe, treatment-resistant depression."
        },
        {
            "icon": "📱",
            "title": "Limit Screen Time & Manage Social Media",
            "description": "Digital overwhelm can worsen concentration, restlessness, and negative thoughts.",
            "tips": [
                "Set screen time limits: Use built-in tools on phones (Digital Wellbeing, Screen Time)",
                "Avoid social media first thing in morning and before bed",
                "Curate feeds: Unfollow accounts that trigger comparison or negativity",
                "Take regular 'digital detoxes': 24-48 hours without screens",
                "Replace scrolling with activities: reading, hobbies, exercise, nature",
                "Turn off non-essential notifications to reduce mental clutter",
                "Use apps for focus: Forest, Freedom (block distracting sites/apps)",
                "If you work on screens, follow 20-20-20 rule: Every 20 min, look at something 20 feet away for 20 sec"
            ],
            "why": "Excessive screen time is linked to increased depression and anxiety. Social media triggers comparison, reduces in-person connection, and disrupts sleep—all depression risk factors."
        }
    ]
    
    for strategy in category3_strategies:
        st.markdown(f"""
        <div class="prevention-card">
            <h4><span>{strategy['icon']}</span> {strategy['title']}</h4>
            <p><strong>{strategy['description']}</strong></p>
            <ul>
                {"".join([f"<li>{tip}</li>" for tip in strategy['tips']])}
            </ul>
            <div class="tips-box">
                <h5>💡 Why This Works:</h5>
                <p>{strategy['why']}</p>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Emergency Resources Section
    st.markdown("""
    <div class="category-section" style="border-left: 5px solid #dc3545; background: #fff5f5;">
        <div class="category-title" style="color: #dc3545;">
            <span class="icon-large">🚨</span>
            <span>Emergency Resources</span>
        </div>
        <div style="padding: 1rem; background: white; border-radius: 10px; margin-top: 1rem;">
            <h4 style="color: #dc3545; margin-bottom: 1rem;">If You're in Crisis:</h4>
            <ul style="line-height: 2; font-size: 1rem;">
                <li><strong>988 Suicide & Crisis Lifeline (US):</strong> Call or text 988 (24/7 support)</li>
                <li><strong>Crisis Text Line:</strong> Text "HELLO" to 741741</li>
                <li><strong>International Association for Suicide Prevention:</strong> <a href="https://www.iasp.info/resources/Crisis_Centres/" target="_blank">Find your country's hotline</a></li>
                <li><strong>Emergency:</strong> Call 911 or go to nearest emergency room</li>
                <li><strong>National Alliance on Mental Illness (NAMI):</strong> 1-800-950-NAMI (6264)</li>
            </ul>
            <p style="margin-top: 1rem; font-weight: 600; color: #dc3545;">
                ⚠️ You are not alone. Reaching out for help is a sign of strength, not weakness.
            </p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Final encouragement
    st.markdown("""
    <div class="prevention-header" style="margin-top: 2rem;">
        <h3 style="color: white; margin-bottom: 0.5rem;">🌟 Remember</h3>
        <p style="font-size: 1rem;">
            Prevention is a journey, not a destination. Small, consistent steps lead to lasting change. 
            Be patient with yourself, and don't hesitate to seek professional help when needed.
        </p>
    </div>
    """, unsafe_allow_html=True)