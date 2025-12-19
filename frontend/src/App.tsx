import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { PracticeScreen } from './pages/PracticeScreen'
import { ProgressView } from './pages/ProgressView'

function App() {
  return (
    <div className="min-h-screen bg-background max-w-auto">
      <Tabs defaultValue="practice" >
        <div className="border-b bg-white">
          <TabsList className="justify-start rounded-none h-auto p-0 bg-transparent">
            <TabsTrigger
              value="practice"
              className="rounded-none border-b-2 border-transparent data-[state=active]:border-primary data-[state=active]:bg-transparent px-6 py-4"
            >
              Practice
            </TabsTrigger>
            <TabsTrigger
              value="progress"
              className="rounded-none border-b-2 border-transparent data-[state=active]:border-primary data-[state=active]:bg-transparent px-6 py-4"
            >
              Progress
            </TabsTrigger>
          </TabsList>
        </div>

        <TabsContent value="practice" className="mt-0">
          <PracticeScreen />
        </TabsContent>

        <TabsContent value="progress" className="mt-0">
          <ProgressView />
        </TabsContent>
      </Tabs>
    </div>
  )
}

export default App
