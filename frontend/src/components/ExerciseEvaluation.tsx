import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { type EvaluationResult } from '@/client'

interface ExerciseEvaluationProps {
  evaluation: EvaluationResult
  userAnswer: string
  onNextExercise: () => void
}

export function ExerciseEvaluation({
  evaluation,
  userAnswer,
  onNextExercise
}: ExerciseEvaluationProps) {
  return (
    <Card className={evaluation.is_correct ? 'border-green-500 bg-green-50' : 'border-red-500 bg-red-50'}>
      <CardHeader>
        <CardTitle className={evaluation.is_correct ? 'text-green-700' : 'text-red-700'}>
          {evaluation.is_correct ? '✓ Correct!' : '✗ Incorrect'}
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div>
          <p className="font-semibold">Your answer:</p>
          <p>{userAnswer}</p>
        </div>

        {!evaluation.is_correct && (
          <div>
            <p className="font-semibold">Correct answer:</p>
            <p>{evaluation.corrected_answer}</p>
          </div>
        )}

        {evaluation.explanation && (
          <p className="italic text-muted-foreground">{evaluation.explanation}</p>
        )}

        <Button onClick={onNextExercise} className="w-full">
          Next Exercise
        </Button>
      </CardContent>
    </Card>
  )
}
