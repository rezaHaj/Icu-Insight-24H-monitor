import unittest
from icu_insight.analyzer import validate_observations, detect_episodes, detect_multivariable_episodes

def obs(hour, hr=80, sbp=120, dbp=80, rr=18, spo2=97, urine=50, intake=70):
    return {"hour":hour,"heart_rate":hr,"systolic_bp":sbp,"diastolic_bp":dbp,
            "respiratory_rate":rr,"spo2":spo2,"urine_ml":urine,"intake_ml":intake}

class AnalyzerTests(unittest.TestCase):
    def test_map_and_balance(self):
        x=validate_observations([obs(0)])[0]
        self.assertAlmostEqual(x["map"], 280/3)
        self.assertEqual(x["fluid_balance_ml"],20)
    def test_episode_consecutive(self):
        data=validate_observations([obs(0,hr=130),obs(1,hr=125),obs(2,hr=80)])
        eps=detect_episodes(data)
        self.assertTrue(any(e["parameter"]=="heart_rate" and e["duration_observations"]==2 for e in eps))
    def test_nonconsecutive_not_episode(self):
        data=validate_observations([obs(0,hr=130),obs(1),obs(2,hr=130)])
        self.assertFalse(any(e["parameter"]=="heart_rate" for e in detect_episodes(data)))
    def test_multivariable_episode(self):
        data=validate_observations([obs(0,hr=130,rr=32),obs(1,hr=125,rr=31),obs(2)])
        self.assertEqual(len(detect_multivariable_episodes(data)),1)
    def test_validation_rejects_bad_spo2(self):
        with self.assertRaises(ValueError):
            validate_observations([obs(0,spo2=120)])

if __name__=="__main__": unittest.main()
