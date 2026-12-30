import DefaultTheme from 'vitepress/theme'
import { h } from 'vue'
import './custom.css'
import GlobalUI from './components/GlobalUI.vue'
import ProgressTracker from './components/ProgressTracker.vue'
import PathPicker from './components/PathPicker.vue'
import ChapterQuiz from './components/ChapterQuiz.vue'
import MarkRead from './components/MarkRead.vue'
import NotFound from './components/NotFound.vue'
import InteractiveRag from './components/InteractiveRag.vue'
import ReadingBar from './components/ReadingBar.vue'
import ChapterIntro from './components/ChapterIntro.vue'
import StudyPlan from './components/StudyPlan.vue'
import RouteTable from './components/RouteTable.vue'

export default {
  extends: DefaultTheme,
  NotFound,
  Layout() {
    return h(DefaultTheme.Layout, null, {
      'not-found': () => h(NotFound),
      'layout-bottom': () => [h(GlobalUI), h(ReadingBar)],
      'doc-before': () => h(ChapterIntro)
      
    })
  },
  enhanceApp({ app }) {
    app.component('ProgressTracker', ProgressTracker)
    app.component('PathPicker', PathPicker)
    app.component('ChapterQuiz', ChapterQuiz)
    app.component('MarkRead', MarkRead)
    app.component('InteractiveRag', InteractiveRag)
    app.component('StudyPlan', StudyPlan)
    app.component('RouteTable', RouteTable)
  }
}
