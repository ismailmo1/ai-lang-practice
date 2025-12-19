import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { type ExerciseResponse } from '@/client'

interface ExercisePromptProps {
  exercise: ExerciseResponse
  userAnswer: string
  loading: boolean
  onAnswerChange: (answer: string) => void
  onSubmit: () => void
}

export function ExercisePrompt({
  exercise,
  userAnswer,
  loading,
  onAnswerChange,
  onSubmit
}: ExercisePromptProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Exercise</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <p className="text-lg">{`${exercise.prompt} (${exercise.base_verb})`}</p>

        {exercise.exercise_type === 'multiple_choice' && exercise.options && (
          <div className="space-y-2">
            {exercise.options.map((option, index) => (
              <label key={index} className="flex items-center space-x-2 cursor-pointer">
                <input
                  type="radio"
                  name="answer"
                  value={option}
                  checked={userAnswer === option}
                  onChange={(e) => onAnswerChange(e.target.value)}
                  className="w-4 h-4"
                />
                <span>{option}</span>
              </label>
            ))}
          </div>
        )}

        {exercise.exercise_type !== 'multiple_choice' && (
          <Input
            value={userAnswer}
            onChange={(e) => onAnswerChange(e.target.value)}
            placeholder="Type your answer here"
            onKeyDown={(e) => e.key === 'Enter' && onSubmit()}
          />
        )}

        <Button onClick={onSubmit} disabled={loading || !userAnswer.trim()} className="w-full">
          {loading ? 'Checking...' : 'Submit Answer'}
        </Button>
      </CardContent>
    </Card>
  )
}
