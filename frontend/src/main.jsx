import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import CenteredTabs from './Header.jsx'
import DataTable from './bookList.jsx'

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <h1>Library Management System</h1>
    <CenteredTabs />
    <DataTable />
  </StrictMode>
)
