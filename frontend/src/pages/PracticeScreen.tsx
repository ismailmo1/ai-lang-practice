import { useState } from 'react'
import { Card, CardContent } from '@/components/ui/card'
import {
  createExercise,
  submitAttempt,
  type ExerciseResponse,
  type EvaluationResult,
  type ExerciseType
} from '@/client'
import { ExerciseSetup } from '@/components/ExerciseSetup'
import { ExercisePrompt } from '@/components/ExercisePrompt'
import { ExerciseEvaluation } from '@/components/ExerciseEvaluation'

export function PracticeScreen() {
  const [difficulty, setDifficulty] = useState<1 | 2 | 3>(1)
  const [exerciseType, setExerciseType] = useState<ExerciseType>('fill_blank')
  const [exercise, setExercise] = useState<ExerciseResponse | null>(null)
  const [userAnswer, setUserAnswer] = useState('')
  const [evaluation, setEvaluation] = useState<EvaluationResult | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string>('')

  const handleStartExercise = async () => {
    setLoading(true)
    setError('')
    setExercise(null)
    setEvaluation(null)
    setUserAnswer('')

    try {
      const response = await createExercise({
        body: { difficulty, exercise_type: exerciseType }
      })
      setExercise(response.data!)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to generate exercise')
    } finally {
      setLoading(false)
    }
  }

  const handleSubmitAnswer = async () => {
    if (!exercise || !userAnswer.trim()) return

    setLoading(true)
    setError('')

    try {
      const response = await submitAttempt({
        body: { exercise_id: exercise.id, user_answer: userAnswer }
      })
      setEvaluation(response.data!)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to submit answer')
    } finally {
      setLoading(false)
    }
  }

  const handleNextExercise = () => {
    setExercise(null)
    setEvaluation(null)
    setUserAnswer('')
  }

  return (
    <div className="mx-auto px-6 py-8 max-w-lg">
      <h1 className="text-3xl font-bold mb-6">Practice Irregular Verbs</h1>

      {!exercise && (
        <ExerciseSetup
          difficulty={difficulty}
          exerciseType={exerciseType}
          loading={loading}
          onDifficultyChange={setDifficulty}
          onExerciseTypeChange={setExerciseType}
          onStartExercise={handleStartExercise}
        />
      )}

      {error && (
        <Card className="border-destructive bg-destructive/10">
          <CardContent className="pt-6 text-destructive">{error}</CardContent>
        </Card>
      )}

      {exercise && !evaluation && (
        <ExercisePrompt
          exercise={exercise}
          userAnswer={userAnswer}
          loading={loading}
          onAnswerChange={setUserAnswer}
          onSubmit={handleSubmitAnswer}
        />
      )}

      {evaluation && (
        <ExerciseEvaluation
          evaluation={evaluation}
          userAnswer={userAnswer}
          onNextExercise={handleNextExercise}
        />
      )}
    </div>
  )
}
