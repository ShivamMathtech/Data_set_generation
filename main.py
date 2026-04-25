# from complex_analysis_gen import ComplexAnalysisGenerator

# if __name__ == "__main__":
#     generator = ComplexAnalysisGenerator(
#         output_dir="complex_analysis",
#         num_samples=1000
#     )

#     generator.generate_dataset()
# from differential_equations_gen import DifferentialEquationsGenerator

# if __name__ == "__main__":
#     generator = DifferentialEquationsGenerator(num_samples=1000)
#     generator.generate_dataset()
# from probability_stats_gen import ProbabilityStatsGenerator

# if __name__ == "__main__":
#     gen = ProbabilityStatsGenerator(num_samples=1000)
#     gen.generate_dataset()
# from abstract_algebra_gen import AbstractAlgebraGenerator

# if __name__ == "__main__":
#     gen = AbstractAlgebraGenerator(num_samples=1000)
#     gen.generate_dataset()
# from discrete_math_gen import DiscreteMathGenerator

# if __name__ == "__main__":
#     gen = DiscreteMathGenerator(num_samples=1000)
#     gen.generate_dataset()
# from basic_math_gen import BasicMathGenerator

# if __name__ == "__main__":
#     gen = BasicMathGenerator(num_samples=1000)
#     gen.generate_dataset()
# from geometry_gen import GeometryGenerator

# if __name__ == "__main__":
#     gen = GeometryGenerator(num_samples=500)
#     gen.generate_dataset()
    
# from sequence_series_gen import SequenceSeriesGenerator

# if __name__ == "__main__":
#     gen = SequenceSeriesGenerator(num_samples=1000)
#     gen.generate_dataset()
# from trigonometry_gen import TrigonometryGenerator

# if __name__ == "__main__":
#     gen = TrigonometryGenerator(num_samples=1000)
#     gen.generate_dataset()
# from number_theory_gen import NumberTheoryGenerator

# if __name__ == "__main__":
#     gen = NumberTheoryGenerator(num_samples=1000)
#     gen.generate_dataset()
# from mixed_math_gen import MixedMathGenerator

# if __name__ == "__main__":
#     gen = MixedMathGenerator(num_samples=1000)
#     gen.generate_dataset()
# from mixed_with_steps_gen import MixedMathWithSteps

# if __name__ == "__main__":
#     generator = MixedMathWithSteps(num_samples=1000)
#     generator.generate_dataset()
from dataset_analyzer import DatasetAnalyzer

if __name__ == "__main__":
    analyzer = DatasetAnalyzer("mixed_steps")  # 👈 your dataset folder
    analyzer.run()