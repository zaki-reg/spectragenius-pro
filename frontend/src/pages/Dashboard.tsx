import { useQuery } from '@tanstack/react-query'
import { databaseAPI, uploadAPI } from '@/lib/api'
import { Database, Upload, Activity, TrendingUp } from 'lucide-react'
import { Link } from 'react-router-dom'

const Dashboard = () => {
  const { data: databases } = useQuery({
    queryKey: ['databases'],
    queryFn: databaseAPI.list,
  })
  
  const { data: files } = useQuery({
    queryKey: ['uploads'],
    queryFn: uploadAPI.list,
  })
  
  const stats = [
    {
      name: 'Databases',
      value: databases?.count || 0,
      icon: Database,
      color: 'bg-blue-500',
      link: '/database',
    },
    {
      name: 'Uploaded Files',
      value: files?.count || 0,
      icon: Upload,
      color: 'bg-green-500',
      link: '/analysis',
    },
    {
      name: 'Total Spectra',
      value: databases?.databases.reduce((acc, db) => acc + (db.spectra_count || 0), 0) || 0,
      icon: Activity,
      color: 'bg-purple-500',
      link: '/database',
    },
    {
      name: 'Analyses',
      value: 0,
      icon: TrendingUp,
      color: 'bg-orange-500',
      link: '/results',
    },
  ]
  
  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-3xl font-bold text-white mb-2">Dashboard</h2>
        <p className="text-slate-400">Welcome to SpectraGenius Pro - Your polymer analysis platform</p>
      </div>
      
      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat) => (
          <Link key={stat.name} to={stat.link}>
            <div className="card hover:scale-105 transition-transform cursor-pointer">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-slate-400 text-sm">{stat.name}</p>
                  <p className="text-3xl font-bold text-white mt-2">{stat.value}</p>
                </div>
                <div className={`${stat.color} p-3 rounded-lg`}>
                  <stat.icon className="w-6 h-6 text-white" />
                </div>
              </div>
            </div>
          </Link>
        ))}
      </div>
      
      {/* Quick Actions */}
      <div className="card">
        <h3 className="text-xl font-bold text-white mb-4">Quick Actions</h3>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <Link to="/analysis" className="btn btn-primary flex items-center justify-center space-x-2">
            <Activity className="w-5 h-5" />
            <span>New Analysis</span>
          </Link>
          <Link to="/database" className="btn btn-secondary flex items-center justify-center space-x-2">
            <Database className="w-5 h-5" />
            <span>Manage Databases</span>
          </Link>
          <button className="btn btn-secondary flex items-center justify-center space-x-2">
            <Upload className="w-5 h-5" />
            <span>Upload Spectra</span>
          </button>
        </div>
      </div>
      
      {/* Recent Databases */}
      <div className="card">
        <h3 className="text-xl font-bold text-white mb-4">Available Databases</h3>
        <div className="space-y-3">
          {databases?.databases.map((db) => (
            <div key={db.name} className="flex items-center justify-between p-4 bg-slate-700 rounded-lg">
              <div className="flex items-center space-x-3">
                <Database className="w-5 h-5 text-primary-500" />
                <div>
                  <p className="text-white font-medium">{db.name}</p>
                  <p className="text-sm text-slate-400">
                    {db.spectra_count} spectra · {(db.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                </div>
              </div>
              <Link to="/database" className="text-primary-500 hover:text-primary-400 text-sm font-medium">
                View →
              </Link>
            </div>
          ))}
        </div>
      </div>
      
      {/* System Status */}
      <div className="card">
        <h3 className="text-xl font-bold text-white mb-4">System Status</h3>
        <div className="space-y-3">
          <div className="flex items-center justify-between">
            <span className="text-slate-400">API Server</span>
            <span className="px-3 py-1 bg-green-500/10 text-green-400 text-sm rounded-full border border-green-500/20">
              Online
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Processing Engine</span>
            <span className="px-3 py-1 bg-green-500/10 text-green-400 text-sm rounded-full border border-green-500/20">
              Ready
            </span>
          </div>
          <div className="flex items-center justify-between">
            <span className="text-slate-400">Database Connection</span>
            <span className="px-3 py-1 bg-green-500/10 text-green-400 text-sm rounded-full border border-green-500/20">
              Connected
            </span>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
