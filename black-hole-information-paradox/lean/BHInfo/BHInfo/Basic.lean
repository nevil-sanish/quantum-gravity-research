import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Smoke test: Mathlib imports resolve from cached oleans. -/
example : Real.log 1 = 0 := Real.log_one
