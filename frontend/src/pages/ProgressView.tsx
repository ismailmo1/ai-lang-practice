import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { getProgress, type ProgressSummary } from '@/client'

export function ProgressView() {
  const [progress, setProgress] = useState<ProgressSummary | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string>('')

  const getSuccessRateColor = (successRate: number) => {
    if (successRate >= 70) return 'text-green-600'
    if (successRate >= 40) return 'text-yellow-600'
    return 'text-red-600'
  }

  const getSuccessRateBackgroundColor = (successRate: number) => {
    if (successRate >= 70) return 'bg-green-600'
    if (successRate >= 40) return 'bg-yellow-600'
    return 'bg-red-600'
  }

  const fetchProgress = async () => {
    setLoading(true)
    setError('')

    try {
      const response = await getProgress()
      setProgress(response.data!)
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch progress')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchProgress()
  }, [])

  if (loading && !progress) {
    return (
      <div className="mx-auto px-6 py-8 max-w-lg text-center">
        <p className="text-muted-foreground">Loading progress...</p>
      </div>
    )
  }

  if (error) {
    return (
      <div className="mx-auto px-6 py-8 max-w-lg">
        <Card className="border-destructive bg-destructive/10">
          <CardContent className="pt-6">
            <p className="text-destructive mb-4">{error}</p>
            <Button onClick={fetchProgress}>Retry</Button>
          </CardContent>
        </Card>
      </div>
    )
  }

  if (!progress) {
    return null
  }

  return (
    <div className="mx-auto px-6 py-8 max-w-lg">
      <h1 className="text-3xl font-bold mb-6">Your Progress</h1>

      <Card className="mb-8">
        <CardHeader>
          <CardTitle>Overall Statistics</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-3 gap-6">
            <div className="text-center">
              <div className="text-4xl font-bold text-foreground">{progress.total_attempts}</div>
              <div className="text-sm text-muted-foreground">Total Attempts</div>
            </div>
            <div className="text-center">
              <div className="text-4xl font-bold text-green-600">{progress.correct_answers}</div>
              <div className="text-sm text-muted-foreground">Correct Answers</div>
            </div>
            <div className="text-center">
              <div className="text-4xl font-bold text-primary">{progress.overall_success_rate.toFixed(1)}%</div>
              <div className="text-sm text-muted-foreground">Success Rate</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <div className="space-y-4">
        <h2 className="text-2xl font-semibold">Performance by Difficulty</h2>
        {progress.by_difficulty.map((difficulty) => (
          <Card key={difficulty.difficulty}>
            <CardContent className="pt-6">
              <div className="flex justify-between items-center mb-4">
                <div>
                  <h3 className="text-lg font-semibold mb-1">
                    Level {difficulty.difficulty} -{' '}
                    {difficulty.difficulty === 1 ? 'Easy' : difficulty.difficulty === 2 ? 'Medium' : 'Hard'}
                  </h3>
                  <p className="text-sm text-muted-foreground">
                    {difficulty.total_attempts} attempts • {difficulty.correct_answers} correct
                  </p>
                </div>
                <div className="text-right">
                  <div
                    className={`text-3xl font-bold ${getSuccessRateColor(difficulty.success_rate)}`}
                  >
                    {difficulty.success_rate.toFixed(1)}%
                  </div>
                </div>
              </div>

              {difficulty.total_attempts > 0 && (
                <div className="w-full bg-secondary rounded-full h-2 overflow-hidden">
                  <div
                    className={`h-full transition-all duration-300 ${getSuccessRateBackgroundColor(difficulty.success_rate)}`}
                    style={{ width: `${difficulty.success_rate}%` }}
                  />
                </div>
              )}
            </CardContent>
          </Card>
        ))}
      </div>

      <Button onClick={fetchProgress} disabled={loading} className="mt-8">
        {loading ? 'Refreshing...' : 'Refresh Progress'}
      </Button>
    </div>
  )
}
