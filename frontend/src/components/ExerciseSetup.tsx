import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Label } from '@/components/ui/label'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { type ExerciseType } from '@/client'

interface ExerciseSetupProps {
  difficulty: 1 | 2 | 3
  exerciseType: ExerciseType
  loading: boolean
  onDifficultyChange: (difficulty: 1 | 2 | 3) => void
  onExerciseTypeChange: (exerciseType: ExerciseType) => void
  onStartExercise: () => void
}

export function ExerciseSetup({
  difficulty,
  exerciseType,
  loading,
  onDifficultyChange,
  onExerciseTypeChange,
  onStartExercise
}: ExerciseSetupProps) {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Start a New Exercise</CardTitle>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="space-y-2">
          <Label>Difficulty</Label>
          <Select value={difficulty.toString()} onValueChange={(v) => onDifficultyChange(Number(v) as 1 | 2 | 3)}>
            <SelectTrigger>
              <SelectValue />
            </SelectTrigger>
            <SelectContent className='bg-white'>
              <SelectItem value="1">1 - Easy</SelectItem>
              <SelectItem value="2">2 - Medium</SelectItem>
              <SelectItem value="3">3 - Hard</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <div className="space-y-2">
          <Label>Exercise Type</Label>
          <Select value={exerciseType} onValueChange={(v) => onExerciseTypeChange(v as ExerciseType)} >
            <SelectTrigger >
              <SelectValue />
            </SelectTrigger>
            <SelectContent className='bg-white'>
              <SelectItem value="fill_blank">Fill in the Blank</SelectItem>
              <SelectItem value="multiple_choice">Multiple Choice</SelectItem>
              <SelectItem value="rewrite">Rewrite Sentence</SelectItem>
            </SelectContent>
          </Select>
        </div>

        <Button onClick={onStartExercise} disabled={loading} className="w-full">
          {loading ? 'Generating...' : 'Start Exercise'}
        </Button>
      </CardContent>
    </Card>
  )
}
