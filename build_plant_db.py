"""
Build Medicinal Plant Database - Generates plants_data.json
All 40 plant classes with Ayurvedic properties
"""
import json, os

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_PATH = os.path.join(PROJECT_DIR, "plants_data.json")

plants = {
    "Aloevera": {
        "common_name": "Aloe Vera", "scientific_name": "Aloe barbadensis miller",
        "hindi_name": "Ghritkumari", "family": "Asphodelaceae",
        "description": "A succulent plant species widely used in traditional medicine for its gel-rich leaves containing vitamins, minerals, and antioxidants.",
        "medicinal_uses": ["Wound healing", "Skin burns treatment", "Digestive aid", "Anti-inflammatory"],
        "health_benefits": ["Soothes sunburns and skin irritation", "Promotes digestive health", "Boosts immunity", "Moisturizes skin naturally", "Reduces dental plaque"],
        "how_to_use": ["Apply fresh gel directly on skin", "Blend gel into juice or smoothie", "Use as hair mask for scalp health", "Add to face packs for glowing skin"],
        "precautions": ["Avoid during pregnancy", "May cause allergic reactions in some individuals", "Do not consume latex portion"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Amla": {
        "common_name": "Indian Gooseberry", "scientific_name": "Phyllanthus emblica",
        "hindi_name": "Amla", "family": "Phyllanthaceae",
        "description": "A powerhouse of Vitamin C, Amla is one of the most important fruits in Ayurveda, used for rejuvenation and longevity.",
        "medicinal_uses": ["Immunity booster", "Hair growth", "Diabetes management", "Eye health"],
        "health_benefits": ["Extremely rich in Vitamin C", "Strengthens hair and prevents greying", "Improves digestion", "Regulates blood sugar", "Enhances liver function"],
        "how_to_use": ["Eat raw or as murabba (preserve)", "Drink amla juice daily", "Use amla oil for hair", "Take as Chyawanprash ingredient"],
        "precautions": ["May increase cold symptoms", "Can lower blood sugar — monitor if diabetic", "Avoid excessive consumption"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sour, Sweet, Bitter, Pungent, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances all three Doshas (Tridosha)"}
    },
    "Amruta_Balli": {
        "common_name": "Giloy / Heart-leaved Moonseed", "scientific_name": "Tinospora cordifolia",
        "hindi_name": "Giloy / Guduchi", "family": "Menispermaceae",
        "description": "Known as 'Amrita' (nectar of immortality) in Ayurveda, Giloy is a powerful immunomodulator and adaptogen.",
        "medicinal_uses": ["Fever reducer", "Immunity booster", "Diabetes management", "Detoxification"],
        "health_benefits": ["Boosts immunity naturally", "Treats chronic fever", "Improves digestion", "Manages diabetes", "Reduces stress and anxiety"],
        "how_to_use": ["Boil stem in water for kadha", "Take giloy juice on empty stomach", "Use as powder with honey", "Consume giloy tablets"],
        "precautions": ["May lower blood sugar excessively", "Avoid in autoimmune diseases without guidance", "Consult doctor if on immunosuppressants"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata, Pitta, Kapha"}
    },
    "Arali": {
        "common_name": "Oleander", "scientific_name": "Nerium oleander",
        "hindi_name": "Kaner", "family": "Apocynaceae",
        "description": "An ornamental shrub with potent medicinal compounds. Used externally in traditional medicine but highly toxic if ingested.",
        "medicinal_uses": ["External skin treatments", "Anti-parasitic (topical)", "Traditional cardiac preparations"],
        "health_benefits": ["Used in controlled Ayurvedic formulations", "Treats skin conditions externally", "Anti-bacterial properties"],
        "how_to_use": ["Only under expert Ayurvedic supervision", "External paste for skin conditions", "Never consume raw — extremely toxic"],
        "precautions": ["HIGHLY TOXIC — never ingest", "Keep away from children", "Use only under qualified practitioner supervision", "All parts of the plant are poisonous"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Reduces Kapha"}
    },
    "Ashoka": {
        "common_name": "Ashoka Tree", "scientific_name": "Saraca asoca",
        "hindi_name": "Ashoka", "family": "Fabaceae",
        "description": "The Ashoka tree is sacred in Indian culture and is one of the most important herbs in Ayurveda for women's health.",
        "medicinal_uses": ["Menstrual disorder treatment", "Uterine tonic", "Anti-inflammatory", "Skin care"],
        "health_benefits": ["Regulates menstrual cycle", "Reduces menstrual pain", "Supports uterine health", "Anti-inflammatory action", "Improves skin complexion"],
        "how_to_use": ["Bark decoction for menstrual issues", "Ashoka powder with milk", "Ashokarishta (fermented preparation)", "Bark paste for skin"],
        "precautions": ["Avoid during pregnancy", "Consult doctor for hormonal conditions", "Not for children"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Ashwagandha": {
        "common_name": "Winter Cherry", "scientific_name": "Withania somnifera",
        "hindi_name": "Ashwagandha", "family": "Solanaceae",
        "description": "One of the most powerful adaptogens in Ayurveda, known for reducing stress, boosting energy, and improving concentration.",
        "medicinal_uses": ["Stress relief", "Strength building", "Sleep improvement", "Cognitive enhancement"],
        "health_benefits": ["Reduces cortisol and stress", "Increases muscle strength", "Improves sleep quality", "Enhances brain function", "Boosts testosterone and fertility"],
        "how_to_use": ["Take root powder with warm milk", "Consume as capsule supplement", "Mix with ghee and honey", "Ashwagandha churna at bedtime"],
        "precautions": ["Avoid during pregnancy", "May interact with thyroid medications", "Start with small doses"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata and Kapha"}
    },
    "Avacado": {
        "common_name": "Avocado", "scientific_name": "Persea americana",
        "hindi_name": "Makhanphal", "family": "Lauraceae",
        "description": "A nutrient-dense fruit rich in healthy fats, potassium, and vitamins. The leaves have traditional medicinal applications.",
        "medicinal_uses": ["Heart health", "Skin nourishment", "Anti-oxidant", "Cholesterol management"],
        "health_benefits": ["Rich in heart-healthy monounsaturated fats", "Lowers bad cholesterol", "Excellent source of potassium", "Supports eye health", "Promotes healthy skin"],
        "how_to_use": ["Eat ripe fruit fresh", "Apply mashed fruit as face mask", "Use oil for cooking and skin", "Leaf tea for traditional remedies"],
        "precautions": ["High in calories — moderate intake", "Allergic reactions possible", "Avoid leaves during pregnancy"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata and Pitta"}
    },
    "Bamboo": {
        "common_name": "Bamboo", "scientific_name": "Bambusa vulgaris",
        "hindi_name": "Baans", "family": "Poaceae",
        "description": "Bamboo shoots and leaves are used in traditional medicine. Vanshlochan (bamboo manna) is a prized Ayurvedic ingredient.",
        "medicinal_uses": ["Respiratory ailments", "Bone strengthening", "Fever management", "Wound healing"],
        "health_benefits": ["Rich in silica for bone health", "Treats cough and asthma", "Low calorie nutritious food", "Anti-inflammatory properties", "Supports joint health"],
        "how_to_use": ["Consume bamboo shoots in cooking", "Take Vanshlochan powder with honey", "Bamboo leaf tea", "Sitopaladi churna (Ayurvedic formula)"],
        "precautions": ["Raw bamboo shoots contain cyanide — must be cooked", "Avoid excessive consumption", "Source from safe areas"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Basale": {
        "common_name": "Malabar Spinach", "scientific_name": "Basella alba",
        "hindi_name": "Poi Saag", "family": "Basellaceae",
        "description": "A nutritious climbing vine used both as a vegetable and in traditional medicine for its mucilaginous properties.",
        "medicinal_uses": ["Digestive health", "Wound healing", "Skin care", "Laxative"],
        "health_benefits": ["Rich in iron and vitamins A, C", "Natural laxative effect", "Promotes wound healing", "Cools the body", "Supports skin health"],
        "how_to_use": ["Cook leaves as a vegetable", "Apply leaf paste on wounds", "Consume juice for constipation", "Use in soups and stews"],
        "precautions": ["May cause loose stools in excess", "Wash thoroughly before use", "Avoid if prone to kidney stones (contains oxalates)"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Bland", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Vata"}
    },
    "Betel": {
        "common_name": "Betel Leaf", "scientific_name": "Piper betle",
        "hindi_name": "Paan", "family": "Piperaceae",
        "description": "A heart-shaped leaf revered in Indian culture with powerful antiseptic, anti-inflammatory and digestive properties.",
        "medicinal_uses": ["Digestive aid", "Oral health", "Wound healing", "Respiratory relief"],
        "health_benefits": ["Excellent digestive stimulant", "Natural antiseptic for wounds", "Relieves cough and cold", "Freshens breath", "Anti-diabetic properties"],
        "how_to_use": ["Chew fresh leaf after meals", "Apply paste on wounds", "Warm leaf poultice for joint pain", "Betel leaf juice with honey for cough"],
        "precautions": ["Avoid with tobacco (carcinogenic combination)", "Excessive chewing stains teeth", "May cause mouth sores in excess"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Betel_Nut": {
        "common_name": "Areca Nut", "scientific_name": "Areca catechu",
        "hindi_name": "Supari", "family": "Arecaceae",
        "description": "The seed of areca palm, used in traditional medicine in controlled doses. Contains alkaloids with stimulant properties.",
        "medicinal_uses": ["Digestive stimulant", "Anti-parasitic", "Oral health (traditional)", "Astringent"],
        "health_benefits": ["Stimulates digestion in small amounts", "Traditional deworming agent", "Astringent properties", "Stimulates alertness"],
        "how_to_use": ["Only in very small controlled amounts", "As part of traditional paan preparation", "Ayurvedic formulations under guidance"],
        "precautions": ["Classified as possible carcinogen by WHO", "Highly addictive", "Avoid regular consumption", "Never use with tobacco"],
        "ayurvedic_properties": {"Rasa (Taste)": "Astringent, Bitter", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Reduces Kapha"}
    },
    "Brahmi": {
        "common_name": "Water Hyssop", "scientific_name": "Bacopa monnieri",
        "hindi_name": "Brahmi", "family": "Plantaginaceae",
        "description": "A legendary Ayurvedic herb for brain health, known to enhance memory, learning ability, and concentration.",
        "medicinal_uses": ["Memory enhancement", "Anxiety relief", "Neuroprotection", "Cognitive function"],
        "health_benefits": ["Significantly improves memory", "Reduces anxiety and stress", "Neuroprotective properties", "Enhances learning speed", "Supports mental clarity"],
        "how_to_use": ["Take Brahmi powder with warm milk", "Brahmi ghrita for brain health", "Fresh leaf juice (2-3 tsp daily)", "Brahmi oil for head massage"],
        "precautions": ["May cause nausea in high doses", "Can increase thyroid hormone levels", "Consult doctor if on sedatives"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata, Pitta, Kapha (Tridosha)"}
    },
    "Castor": {
        "common_name": "Castor Plant", "scientific_name": "Ricinus communis",
        "hindi_name": "Arandi", "family": "Euphorbiaceae",
        "description": "Known for castor oil extracted from its seeds, widely used in Ayurveda for joint pain, constipation, and skin care.",
        "medicinal_uses": ["Laxative", "Joint pain relief", "Skin moisturizer", "Hair growth"],
        "health_benefits": ["Relieves constipation effectively", "Reduces arthritis pain", "Promotes hair growth", "Moisturizes dry skin", "Anti-inflammatory action"],
        "how_to_use": ["Apply castor oil on joints", "Take small amount orally as laxative", "Use oil for hair scalp massage", "Castor oil pack for abdominal pain"],
        "precautions": ["Seeds are HIGHLY TOXIC (contain ricin)", "Only use processed oil", "Avoid during pregnancy", "Excess oral use causes severe diarrhea"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata primarily"}
    },
    "Curry_Leaf": {
        "common_name": "Curry Leaf", "scientific_name": "Murraya koenigii",
        "hindi_name": "Kadi Patta", "family": "Rutaceae",
        "description": "Aromatic leaves used extensively in Indian cooking with remarkable health benefits for hair, digestion, and blood sugar.",
        "medicinal_uses": ["Diabetes management", "Hair health", "Digestive aid", "Cholesterol control"],
        "health_benefits": ["Helps control blood sugar", "Prevents premature hair greying", "Rich in antioxidants", "Aids digestion", "Reduces bad cholesterol"],
        "how_to_use": ["Add fresh leaves to cooking (tadka)", "Chew raw leaves on empty stomach", "Curry leaf powder in buttermilk", "Curry leaf oil for hair"],
        "precautions": ["Generally very safe", "May lower blood sugar — monitor if diabetic", "Source organically to avoid pesticides"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Doddapatre": {
        "common_name": "Mexican Mint / Indian Borage", "scientific_name": "Coleus amboinicus",
        "hindi_name": "Patharchur", "family": "Lamiaceae",
        "description": "A thick, fleshy aromatic herb widely used in South Indian traditional medicine for cough, cold, and respiratory ailments.",
        "medicinal_uses": ["Cough and cold remedy", "Respiratory relief", "Digestive aid", "Anti-inflammatory"],
        "health_benefits": ["Effective cough suppressant", "Clears nasal congestion", "Soothes sore throat", "Aids digestion", "Anti-microbial properties"],
        "how_to_use": ["Extract juice from leaves for cough", "Fry leaves in ghee for children's cold", "Make decoction with pepper and cumin", "Chew fresh leaves for sore throat"],
        "precautions": ["Avoid excessive consumption during pregnancy", "May cause skin irritation in sensitive individuals", "Use in moderation"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent, Bitter", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Ekka": {
        "common_name": "Crown Flower / Giant Milkweed", "scientific_name": "Calotropis gigantea",
        "hindi_name": "Aak / Madar", "family": "Apocynaceae",
        "description": "A medicinal plant used in traditional Ayurvedic preparations. The latex and leaves have potent therapeutic properties when used correctly.",
        "medicinal_uses": ["Skin disease treatment", "Pain relief", "Anti-inflammatory", "Digestive disorders"],
        "health_benefits": ["Treats skin infections", "Reduces swelling and pain", "Manages digestive issues", "Anti-microbial action"],
        "how_to_use": ["Leaf poultice for swelling (external)", "Root bark in Ayurvedic formulations", "Flower extract under practitioner guidance", "Latex application for skin (diluted)"],
        "precautions": ["Latex is caustic and toxic in raw form", "Never consume without expert processing", "Keep away from eyes", "Use only under Ayurvedic practitioner supervision"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Reduces Kapha and Vata"}
    },
    "Ganike": {
        "common_name": "Solanum / Turkey Berry", "scientific_name": "Solanum torvum",
        "hindi_name": "Badi Kateri", "family": "Solanaceae",
        "description": "A thorny shrub with small berries used in traditional medicine for liver protection, cough, and as an anti-parasitic agent.",
        "medicinal_uses": ["Liver protection", "Cough remedy", "Anti-parasitic", "Immune support"],
        "health_benefits": ["Protects liver cells", "Treats persistent cough", "Anti-parasitic action", "Rich in iron", "Supports cardiovascular health"],
        "how_to_use": ["Cook berries as vegetable", "Dried berry powder with honey", "Berry decoction for cough", "Leaf paste for skin infections"],
        "precautions": ["Unripe berries may be mildly toxic", "Avoid during pregnancy", "Consume only well-cooked berries"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha"}
    },
    "Gauva": {
        "common_name": "Guava", "scientific_name": "Psidium guajava",
        "hindi_name": "Amrud", "family": "Myrtaceae",
        "description": "A tropical fruit rich in Vitamin C, fiber, and antioxidants. Guava leaves are highly valued in traditional medicine.",
        "medicinal_uses": ["Diarrhea treatment", "Blood sugar regulation", "Immunity booster", "Weight management"],
        "health_benefits": ["Extremely high in Vitamin C", "Guava leaf tea controls blood sugar", "Treats diarrhea effectively", "Boosts immunity", "Aids weight loss"],
        "how_to_use": ["Eat ripe fruit daily", "Boil leaves for anti-diarrheal tea", "Guava leaf extract for diabetes", "Apply crushed leaves on wounds"],
        "precautions": ["Excess consumption may cause bloating", "Seeds may cause appendicitis concern", "Monitor blood sugar if diabetic"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Geranium": {
        "common_name": "Geranium", "scientific_name": "Pelargonium graveolens",
        "hindi_name": "Geranium", "family": "Geraniaceae",
        "description": "An aromatic plant whose essential oil is widely used in aromatherapy for stress relief, skin care, and hormonal balance.",
        "medicinal_uses": ["Aromatherapy", "Skin care", "Hormonal balance", "Wound healing"],
        "health_benefits": ["Reduces stress and anxiety", "Balances hormones", "Anti-aging skin benefits", "Natural insect repellent", "Reduces inflammation"],
        "how_to_use": ["Use essential oil in diffuser", "Dilute oil for skin application", "Add to bath water for relaxation", "Rose geranium tea (food-grade only)"],
        "precautions": ["Essential oil must be diluted before skin use", "Avoid during pregnancy", "May cause skin sensitivity", "Not for internal use without guidance"],
        "ayurvedic_properties": {"Rasa (Taste)": "Astringent, Bitter", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta"}
    },
    "Henna": {
        "common_name": "Henna", "scientific_name": "Lawsonia inermis",
        "hindi_name": "Mehndi", "family": "Lythraceae",
        "description": "Famous for natural hair coloring and body art, Henna also has cooling, anti-fungal, and wound-healing properties.",
        "medicinal_uses": ["Hair conditioning", "Cooling agent", "Anti-fungal", "Wound healing"],
        "health_benefits": ["Natural hair dye and conditioner", "Cools the body", "Treats fungal infections", "Heals minor burns", "Strengthens nails"],
        "how_to_use": ["Apply leaf paste on hair", "Henna paste on palms and feet for cooling", "Leaf decoction for mouth ulcers", "Paste on minor burns"],
        "precautions": ["Patch test before hair application", "Avoid black henna (contains PPD chemical)", "May dry hair if used excessively"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Hibiscus": {
        "common_name": "Hibiscus", "scientific_name": "Hibiscus rosa-sinensis",
        "hindi_name": "Gudhal", "family": "Malvaceae",
        "description": "A vibrant flowering plant celebrated in Ayurveda for hair care, heart health, and its ability to lower blood pressure.",
        "medicinal_uses": ["Hair care", "Blood pressure management", "Menstrual regulation", "Skin care"],
        "health_benefits": ["Prevents hair fall and greying", "Lowers blood pressure naturally", "Rich in Vitamin C", "Promotes glowing skin", "Regulates menstrual cycle"],
        "how_to_use": ["Grind flowers for hair paste", "Hibiscus tea for blood pressure", "Flower paste as face pack", "Hibiscus oil for hair massage"],
        "precautions": ["May lower blood pressure excessively", "Avoid during pregnancy (emmenagogue)", "May interact with diabetes medications"],
        "ayurvedic_properties": {"Rasa (Taste)": "Astringent, Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Honge": {
        "common_name": "Indian Beech / Pongamia", "scientific_name": "Millettia pinnata",
        "hindi_name": "Karanj", "family": "Fabaceae",
        "description": "A hardy tree whose seed oil and leaves are used in traditional medicine for skin diseases, wound healing, and anti-microbial purposes.",
        "medicinal_uses": ["Skin disease treatment", "Anti-parasitic", "Wound healing", "Anti-inflammatory"],
        "health_benefits": ["Treats eczema and psoriasis", "Anti-microbial properties", "Heals wounds", "Natural insect repellent", "Anti-rheumatic action"],
        "how_to_use": ["Apply karanj oil on skin conditions", "Leaf paste for wounds", "Seed oil for external application", "Bark decoction for bleeding gums"],
        "precautions": ["For external use primarily", "Seed oil should not be ingested", "May cause skin irritation in sensitive individuals", "Consult Ayurvedic practitioner"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Insulin": {
        "common_name": "Insulin Plant", "scientific_name": "Costus igneus",
        "hindi_name": "Insulin Paudha", "family": "Costaceae",
        "description": "Named for its remarkable ability to help manage blood sugar levels naturally. The leaves are consumed to support diabetic care.",
        "medicinal_uses": ["Blood sugar regulation", "Diabetes support", "Antioxidant", "Kidney health"],
        "health_benefits": ["Helps lower blood sugar levels", "Natural diabetes management aid", "Antioxidant properties", "Supports kidney function", "Anti-inflammatory action"],
        "how_to_use": ["Chew one fresh leaf daily in morning", "Dry leaves and make powder", "Leaf decoction as tea", "Insulin plant leaf juice"],
        "precautions": ["Not a replacement for diabetes medication", "Monitor blood sugar regularly", "Consult doctor before use", "May cause hypoglycemia with medication"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Jasmine": {
        "common_name": "Jasmine", "scientific_name": "Jasminum officinale",
        "hindi_name": "Chameli", "family": "Oleaceae",
        "description": "A fragrant flower used in Ayurveda for its calming properties, skin benefits, and as a natural remedy for stress and headaches.",
        "medicinal_uses": ["Stress relief", "Skin care", "Headache remedy", "Antiseptic"],
        "health_benefits": ["Calms the nervous system", "Natural antidepressant", "Improves skin elasticity", "Relieves headaches", "Anti-bacterial properties"],
        "how_to_use": ["Jasmine essential oil for aromatherapy", "Flower tea for relaxation", "Apply jasmine oil on temples for headache", "Flower paste for skin care"],
        "precautions": ["Essential oil must be diluted", "Avoid during early pregnancy", "May cause allergic reactions in some"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta"}
    },
    "Lemon": {
        "common_name": "Lemon", "scientific_name": "Citrus limon",
        "hindi_name": "Nimbu", "family": "Rutaceae",
        "description": "A citrus fruit universally known for its high Vitamin C content. Lemon is a staple in traditional medicine for detoxification and immunity.",
        "medicinal_uses": ["Immunity booster", "Digestive aid", "Detoxification", "Skin brightening"],
        "health_benefits": ["Rich in Vitamin C and antioxidants", "Aids digestion and detox", "Boosts immunity", "Promotes clear skin", "Supports weight management"],
        "how_to_use": ["Warm lemon water in morning", "Lemon juice with honey for cold", "Apply on skin for brightening", "Add to salads and food"],
        "precautions": ["Acidic — can erode tooth enamel", "May worsen acid reflux", "Avoid direct sun exposure after skin application"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sour", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata and Kapha"}
    },
    "Lemon_grass": {
        "common_name": "Lemon Grass", "scientific_name": "Cymbopogon citratus",
        "hindi_name": "Nimbu Ghas", "family": "Poaceae",
        "description": "An aromatic grass with a fresh citrus flavor, widely used in teas and traditional medicine for fever, pain, and digestive issues.",
        "medicinal_uses": ["Fever reducer", "Pain relief", "Digestive aid", "Detoxification"],
        "health_benefits": ["Reduces fever naturally", "Relieves muscle and joint pain", "Excellent digestive tea", "Detoxifies the body", "Anti-anxiety properties"],
        "how_to_use": ["Brew fresh stalks as tea", "Add to soups and curries", "Lemongrass oil for massage", "Inhale steam for congestion"],
        "precautions": ["May lower blood sugar", "Avoid essential oil during pregnancy", "May cause allergic reactions in citrus-sensitive people"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent, Bitter", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Mango": {
        "common_name": "Mango", "scientific_name": "Mangifera indica",
        "hindi_name": "Aam", "family": "Anacardiaceae",
        "description": "The 'King of Fruits' in India. Mango leaves, bark, and fruit all have medicinal properties in Ayurveda.",
        "medicinal_uses": ["Diabetes management (leaves)", "Immunity boosting", "Digestive health", "Skin nourishment"],
        "health_benefits": ["Mango leaves may lower blood sugar", "Rich in Vitamin A and C", "Boosts immunity", "Improves digestion", "Supports skin and eye health"],
        "how_to_use": ["Soak mango leaves overnight, drink water in morning", "Eat ripe fruit in moderation", "Dried mango leaf powder for diabetes", "Raw mango for digestive chutney"],
        "precautions": ["Excess ripe mango can spike blood sugar", "Sap may cause skin allergy", "Avoid overeating — high in natural sugars"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Sour", "Virya (Potency)": "Cold (ripe), Hot (unripe)", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Ripe: Balances Vata; Unripe: Aggravates Pitta"}
    },
    "Mint": {
        "common_name": "Mint / Peppermint", "scientific_name": "Mentha spicata",
        "hindi_name": "Pudina", "family": "Lamiaceae",
        "description": "A refreshing herb with potent digestive, cooling, and anti-nausea properties. One of the most widely used culinary herbs.",
        "medicinal_uses": ["Digestive aid", "Nausea relief", "Headache remedy", "Oral freshener"],
        "health_benefits": ["Relieves indigestion and bloating", "Cures nausea naturally", "Freshens breath", "Reduces headache", "Cooling effect on body"],
        "how_to_use": ["Add fresh leaves to water (mint water)", "Mint chutney with meals", "Peppermint tea for digestion", "Apply mint oil on temples for headache"],
        "precautions": ["May worsen acid reflux in some", "Peppermint oil not for infants", "Excessive use may cause heartburn"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Nagadali": {
        "common_name": "Nagadali / Ceylon Leadwort", "scientific_name": "Plumbago zeylanica",
        "hindi_name": "Chitrak", "family": "Plumbaginaceae",
        "description": "A potent Ayurvedic herb known for its digestive fire (Agni) enhancing properties. Used to treat sluggish digestion and metabolism.",
        "medicinal_uses": ["Digestive stimulant", "Metabolic booster", "Anti-rheumatic", "Skin conditions"],
        "health_benefits": ["Ignites digestive fire (Agni)", "Boosts metabolism", "Treats rheumatic pain", "Anti-microbial action", "Supports liver health"],
        "how_to_use": ["Root powder with buttermilk", "Chitrak haritaki (Ayurvedic formula)", "External paste for joint pain", "Under Ayurvedic practitioner guidance"],
        "precautions": ["Root is caustic — handle carefully", "Not for pregnant women", "Use only under expert guidance", "Avoid high doses — can be toxic"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Neem": {
        "common_name": "Neem", "scientific_name": "Azadirachta indica",
        "hindi_name": "Neem", "family": "Meliaceae",
        "description": "Called the 'Village Pharmacy' in India, Neem is one of the most versatile medicinal plants with anti-bacterial, anti-fungal, and blood-purifying properties.",
        "medicinal_uses": ["Blood purification", "Skin care", "Anti-bacterial", "Dental health"],
        "health_benefits": ["Purifies blood naturally", "Treats acne and skin diseases", "Powerful anti-bacterial and anti-fungal", "Promotes dental health", "Boosts immunity"],
        "how_to_use": ["Chew neem leaves on empty stomach", "Apply neem paste on skin", "Neem water for bathing", "Use neem twigs as toothbrush (datun)"],
        "precautions": ["Very bitter — start with small amounts", "Avoid during pregnancy", "May reduce fertility — avoid if trying to conceive", "Not for infants"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Nithyapushpa": {
        "common_name": "Periwinkle / Sadabahar", "scientific_name": "Catharanthus roseus",
        "hindi_name": "Sadabahar", "family": "Apocynaceae",
        "description": "A plant of immense pharmaceutical importance. Contains vincristine and vinblastine — alkaloids used in cancer chemotherapy drugs.",
        "medicinal_uses": ["Diabetes management", "Cancer treatment compounds", "Wound healing", "Blood pressure"],
        "health_benefits": ["Helps regulate blood sugar", "Source of anti-cancer alkaloids", "Treats minor wounds", "May help lower blood pressure", "Anti-microbial properties"],
        "how_to_use": ["Chew 2-3 fresh flowers for diabetes", "Flower decoction (small quantity)", "Leaf paste on wounds", "Only under medical supervision for serious conditions"],
        "precautions": ["TOXIC in large doses", "Never self-medicate for cancer", "Can cause severe side effects", "Use only under qualified medical guidance"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Nooni": {
        "common_name": "Noni / Indian Mulberry", "scientific_name": "Morinda citrifolia",
        "hindi_name": "Noni", "family": "Rubiaceae",
        "description": "A tropical fruit known as the 'queen of health plants' with potent antioxidant, anti-inflammatory, and immune-boosting properties.",
        "medicinal_uses": ["Immunity booster", "Pain relief", "Anti-inflammatory", "Anti-cancer research"],
        "health_benefits": ["Powerful antioxidant", "Boosts immune system", "Reduces inflammation", "May help manage pain", "Supports cardiovascular health"],
        "how_to_use": ["Drink noni fruit juice (diluted)", "Noni leaf tea", "Fruit extract capsules", "Leaf poultice for wounds"],
        "precautions": ["Strong taste and odor", "May interact with blood pressure medications", "Avoid during pregnancy", "High potassium — caution with kidney issues"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Vata and Kapha"}
    },
    "Pappaya": {
        "common_name": "Papaya", "scientific_name": "Carica papaya",
        "hindi_name": "Papita", "family": "Caricaceae",
        "description": "A tropical fruit with powerful digestive enzymes (papain). Papaya leaves are famous for boosting platelet count in dengue fever.",
        "medicinal_uses": ["Dengue treatment (leaf extract)", "Digestive aid", "Wound healing", "Skin care"],
        "health_benefits": ["Boosts platelet count (dengue)", "Contains papain for digestion", "Rich in Vitamin A and C", "Promotes wound healing", "Anti-inflammatory properties"],
        "how_to_use": ["Eat ripe fruit for digestion", "Papaya leaf juice for dengue", "Apply raw papaya on wounds", "Face pack from ripe papaya"],
        "precautions": ["Avoid unripe papaya during pregnancy (contains latex)", "Papaya seeds in excess can be harmful", "May interact with blood thinners"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Bitter (unripe)", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata and Kapha"}
    },
    "Pepper": {
        "common_name": "Black Pepper", "scientific_name": "Piper nigrum",
        "hindi_name": "Kali Mirch", "family": "Piperaceae",
        "description": "The 'King of Spices'. Black pepper contains piperine which enhances the absorption of nutrients and medicines in the body.",
        "medicinal_uses": ["Bioavailability enhancer", "Cold and cough remedy", "Digestive stimulant", "Anti-inflammatory"],
        "health_benefits": ["Enhances nutrient absorption", "Relieves cold and cough", "Stimulates digestion", "Anti-inflammatory properties", "Supports weight loss"],
        "how_to_use": ["Add to warm milk with turmeric", "Pepper powder with honey for cough", "Use in daily cooking", "Trikatu churna (Ayurvedic combo)"],
        "precautions": ["Excess can cause gastric irritation", "May interact with certain medications", "Avoid in stomach ulcer conditions"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Pomegranate": {
        "common_name": "Pomegranate", "scientific_name": "Punica granatum",
        "hindi_name": "Anar", "family": "Lythraceae",
        "description": "A superfruit rich in antioxidants, used in Ayurveda for heart health, blood purification, and digestive wellness.",
        "medicinal_uses": ["Heart health", "Blood purification", "Digestive health", "Anti-aging"],
        "health_benefits": ["Extremely rich in antioxidants", "Improves heart health", "Purifies blood and boosts hemoglobin", "Anti-aging properties", "Supports digestive health"],
        "how_to_use": ["Eat fresh seeds daily", "Drink pomegranate juice", "Dried peel powder for digestion", "Peel decoction for diarrhea"],
        "precautions": ["Juice may interact with blood thinners", "High sugar content — moderate if diabetic", "Peel should be used in small amounts"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Astringent, Sour", "Virya (Potency)": "Neither hot nor cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances all three Doshas (Tridosha)"}
    },
    "Raktachandini": {
        "common_name": "Red Sandalwood", "scientific_name": "Pterocarpus santalinus",
        "hindi_name": "Lal Chandan / Raktachandan", "family": "Fabaceae",
        "description": "A precious wood valued in Ayurveda for its cooling, anti-inflammatory, and skin-brightening properties.",
        "medicinal_uses": ["Skin brightening", "Anti-inflammatory", "Cooling agent", "Blood purification"],
        "health_benefits": ["Improves skin complexion", "Reduces acne and dark spots", "Cooling effect on the body", "Anti-inflammatory action", "Blood purifying properties"],
        "how_to_use": ["Apply sandalwood paste on face", "Mix powder with rose water for face pack", "Internal use in Ayurvedic formulations", "Cooling drink with milk"],
        "precautions": ["Ensure authentic sourcing (often adulterated)", "Patch test before skin application", "Do not ingest without guidance"],
        "ayurvedic_properties": {"Rasa (Taste)": "Bitter, Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta and Kapha"}
    },
    "Rose": {
        "common_name": "Rose", "scientific_name": "Rosa centifolia",
        "hindi_name": "Gulab", "family": "Rosaceae",
        "description": "Beyond its beauty and fragrance, Rose has profound cooling, heart-tonic, and mood-elevating properties in Ayurveda.",
        "medicinal_uses": ["Skin toner", "Mood enhancer", "Digestive coolant", "Eye care"],
        "health_benefits": ["Natural skin toner and hydrator", "Elevates mood and reduces depression", "Cools the digestive system", "Rich in Vitamin C", "Soothes tired eyes"],
        "how_to_use": ["Use rose water as face toner", "Drink gulkand (rose petal preserve) with milk", "Rose petal tea for relaxation", "Rose water drops for tired eyes"],
        "precautions": ["Use food-grade roses only", "Commercial rose water may contain chemicals", "Allergic reactions rare but possible"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet, Astringent, Bitter", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Pitta primarily"}
    },
    "Sapota": {
        "common_name": "Sapodilla / Chiku", "scientific_name": "Manilkara zapota",
        "hindi_name": "Chiku", "family": "Sapotaceae",
        "description": "A sweet tropical fruit rich in natural sugars, fiber, and tannins. Both fruit and bark have traditional medicinal uses.",
        "medicinal_uses": ["Digestive health", "Energy booster", "Anti-inflammatory", "Diarrhea treatment"],
        "health_benefits": ["High in dietary fiber", "Natural energy booster", "Anti-inflammatory properties", "Bark treats diarrhea", "Supports bone health (calcium, phosphorus)"],
        "how_to_use": ["Eat ripe fruit fresh", "Bark decoction for diarrhea", "Seed paste for kidney stones (traditional)", "Fruit pulp face pack for glowing skin"],
        "precautions": ["Unripe sapota causes mouth ulcers", "Seeds should not be swallowed (sharp edges)", "High sugar — consume in moderation if diabetic"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sweet", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sweet", "Dosha Effect": "Balances Vata and Pitta"}
    },
    "Tulasi": {
        "common_name": "Holy Basil / Tulsi", "scientific_name": "Ocimum tenuiflorum",
        "hindi_name": "Tulsi", "family": "Lamiaceae",
        "description": "The 'Queen of Herbs' in Ayurveda. Tulsi is worshipped in Indian homes and is one of the most powerful adaptogens known.",
        "medicinal_uses": ["Respiratory health", "Immunity booster", "Stress relief", "Anti-microbial"],
        "health_benefits": ["Treats cough, cold, and flu", "Powerful adaptogen for stress", "Boosts immunity significantly", "Purifies blood", "Supports respiratory health"],
        "how_to_use": ["Chew 4-5 fresh leaves daily", "Tulsi tea (kadha) with ginger", "Tulsi drops in warm water", "Tulsi honey for sore throat"],
        "precautions": ["May reduce fertility in high doses", "Blood-thinning effect — caution before surgery", "Avoid chewing directly — may stain teeth"],
        "ayurvedic_properties": {"Rasa (Taste)": "Pungent, Bitter", "Virya (Potency)": "Hot", "Vipaka (Post-digestive)": "Pungent", "Dosha Effect": "Balances Kapha and Vata"}
    },
    "Wood_sorel": {
        "common_name": "Wood Sorrel / Indian Sorrel", "scientific_name": "Oxalis corniculata",
        "hindi_name": "Tinpatiya / Changeri", "family": "Oxalidaceae",
        "description": "A small clover-like herb with tangy flavor, used in Ayurveda for digestive issues, piles, and skin conditions.",
        "medicinal_uses": ["Digestive aid", "Piles treatment", "Skin conditions", "Appetizer"],
        "health_benefits": ["Improves appetite", "Treats piles and fissures", "Aids digestion", "Anti-scorbutic (Vitamin C)", "Cooling effect on body"],
        "how_to_use": ["Fresh leaf juice for digestion", "Leaf paste for skin conditions", "Decoction for piles", "Add to salads (small quantity)"],
        "precautions": ["Contains oxalic acid — avoid with kidney stones", "Use in moderation only", "Not for long-term continuous use"],
        "ayurvedic_properties": {"Rasa (Taste)": "Sour, Astringent", "Virya (Potency)": "Cold", "Vipaka (Post-digestive)": "Sour", "Dosha Effect": "Balances Pitta and Kapha"}
    }
}

def validate(data):
    required = ["common_name","scientific_name","hindi_name","family","description",
                "medicinal_uses","health_benefits","how_to_use","precautions","ayurvedic_properties"]
    errors = []
    for k,v in data.items():
        for field in required:
            if field not in v or not v[field]:
                errors.append(f"{k}: missing '{field}'")
    return errors

if __name__ == "__main__":
    print("="*50)
    print("  Building Medicinal Plant Database")
    print("="*50)

    errors = validate(plants)
    if errors:
        print(f"\n[ERROR] Validation failed:")
        for e in errors: print(f"  - {e}")
    else:
        print(f"\n[OK] All {len(plants)} plants validated successfully")

    with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
        json.dump(plants, f, indent=2, ensure_ascii=False)
    print(f"[OK] Saved: {OUTPUT_PATH}")
    print(f"[OK] Total plants: {len(plants)}")

    # Verify by reading back
    with open(OUTPUT_PATH, 'r', encoding='utf-8') as f:
        check = json.load(f)
    print(f"[OK] Verification: {len(check)} plants loaded back successfully")
    print("="*50)
