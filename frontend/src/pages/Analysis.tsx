import { useState } from 'react'
import { useMutation, useQuery } from '@tanstack/react-query'
import { uploadAPI, analysisAPI, databaseAPI, ProcessingParams } from '@/lib/api'
import { Upload, Play, Settings as SettingsIcon, Loader2 } from 'lucide-react'
import SpectrumPlot from '@/components/SpectrumPlot'
import ResultsTable from '@/components/ResultsTable'

const Analysis = () => {
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [uploadedPath, setUploadedPath] = useState<string>('')
  const [sampleName, setSampleName] = useState('Unknown Sample')
  const [selectedDatabase, setSelectedDatabase] = useState('comprehensive_polymer_library')
  const [results, setResults] = useState<any>(null)
  
  const [params, setParams] = useState<ProcessingParams>({
    baseline_correction: true,
    smoothing: true,
    normalization: 'minmax',
    derivative_order: 0,
    remove_spikes: false,
  })
  
  const { data: databases } = useQuery({
    queryKey: ['databases'],
    queryFn: databaseAPI.list,
  })
  
  const uploadMutation = useMutation({
    mutationFn: uploadAPI.uploadFile,
    onSuccess: (data) => {
      setUploadedPath(data.file_path)
    },
  })
  
  const analysisMutation = useMutation({
    mutationFn: () => analysisAPI.identify(
      uploadedPath,
      selectedDatabase,
      params,
      sampleName,
      5,
      'pearson'
    ),
    onSuccess: (data) => {
      setResults(data)
    },
  })
  
  const handleFileSelect = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      const file = e.target.files[0]
      setSelectedFile(file)
      uploadMutation.mutate(file)
    }
  }
  
  const handleAnalyze = () => {
    if (uploadedPath) {
      analysisMutation.mutate()
    }
  }
  
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-3xl font-bold text-white mb-2">Spectral Analysis</h2>
        <p className="text-slate-400">Upload and analyze FTIR/XRD spectra</p>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Configuration Panel */}
        <div className="lg:col-span-1 space-y-6">
          {/* File Upload */}
          <div className="card">
            <h3 className="text-lg font-bold text-white mb-4 flex items-center space-x-2">
              <Upload className="w-5 h-5" />
              <span>Upload Spectrum</span>
            </h3>
            
            <label className="block">
              <div className="border-2 border-dashed border-slate-600 rounded-lg p-8 text-center hover:border-primary-500 transition-colors cursor-pointer">
                {uploadMutation.isPending ? (
                  <Loader2 className="w-12 h-12 mx-auto text-primary-500 animate-spin" />
                ) : selectedFile ? (
                  <div>
                    <Upload className="w-12 h-12 mx-auto text-green-500 mb-2" />
                    <p className="text-white font-medium">{selectedFile.name}</p>
                    <p className="text-sm text-slate-400 mt-1">
                      {(selectedFile.size / 1024).toFixed(2)} KB
                    </p>
                  </div>
                ) : (
                  <div>
                    <Upload className="w-12 h-12 mx-auto text-slate-400 mb-2" />
                    <p className="text-white">Drop file here or click to upload</p>
                    <p className="text-sm text-slate-400 mt-1">CSV, JCAMP-DX, TXT</p>
                  </div>
                )}
              </div>
              <input
                type="file"
                className="hidden"
                accept=".csv,.jdx,.dx,.txt"
                onChange={handleFileSelect}
              />
            </label>
          </div>
          
          {/* Configuration */}
          <div className="card">
            <h3 className="text-lg font-bold text-white mb-4 flex items-center space-x-2">
              <SettingsIcon className="w-5 h-5" />
              <span>Configuration</span>
            </h3>
            
            <div className="space-y-4">
              <div>
                <label className="block text-sm text-slate-400 mb-2">Sample Name</label>
                <input
                  type="text"
                  className="input"
                  value={sampleName}
                  onChange={(e) => setSampleName(e.target.value)}
                />
              </div>
              
              <div>
                <label className="block text-sm text-slate-400 mb-2">Database</label>
                <select
                  className="input"
                  value={selectedDatabase}
                  onChange={(e) => setSelectedDatabase(e.target.value)}
                >
                  {databases?.databases.map((db) => (
                    <option key={db.name} value={db.name}>
                      {db.name} ({db.spectra_count} spectra)
                    </option>
                  ))}
                </select>
              </div>
              
              <div className="space-y-2">
                <label className="flex items-center space-x-2">
                  <input
                    type="checkbox"
                    checked={params.baseline_correction}
                    onChange={(e) => setParams({ ...params, baseline_correction: e.target.checked })}
                    className="w-4 h-4 text-primary-600 rounded"
                  />
                  <span className="text-white">Baseline Correction</span>
                </label>
                
                <label className="flex items-center space-x-2">
                  <input
                    type="checkbox"
                    checked={params.smoothing}
                    onChange={(e) => setParams({ ...params, smoothing: e.target.checked })}
                    className="w-4 h-4 text-primary-600 rounded"
                  />
                  <span className="text-white">Smoothing</span>
                </label>
                
                <label className="flex items-center space-x-2">
                  <input
                    type="checkbox"
                    checked={params.remove_spikes}
                    onChange={(e) => setParams({ ...params, remove_spikes: e.target.checked })}
                    className="w-4 h-4 text-primary-600 rounded"
                  />
                  <span className="text-white">Remove Spikes</span>
                </label>
              </div>
              
              <div>
                <label className="block text-sm text-slate-400 mb-2">Normalization</label>
                <select
                  className="input"
                  value={params.normalization}
                  onChange={(e) => setParams({ ...params, normalization: e.target.value })}
                >
                  <option value="minmax">Min-Max</option>
                  <option value="vector">Vector</option>
                  <option value="area">Area</option>
                  <option value="peak">Peak</option>
                </select>
              </div>
              
              <div>
                <label className="block text-sm text-slate-400 mb-2">Derivative Order</label>
                <select
                  className="input"
                  value={params.derivative_order}
                  onChange={(e) => setParams({ ...params, derivative_order: parseInt(e.target.value) })}
                >
                  <option value="0">None (0)</option>
                  <option value="1">First (1)</option>
                  <option value="2">Second (2)</option>
                </select>
              </div>
            </div>
          </div>
          
          {/* Run Analysis Button */}
          <button
            onClick={handleAnalyze}
            disabled={!uploadedPath || analysisMutation.isPending}
            className="btn btn-primary w-full flex items-center justify-center space-x-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            {analysisMutation.isPending ? (
              <>
                <Loader2 className="w-5 h-5 animate-spin" />
                <span>Analyzing...</span>
              </>
            ) : (
              <>
                <Play className="w-5 h-5" />
                <span>Run Analysis</span>
              </>
            )}
          </button>
        </div>
        
        {/* Results Panel */}
        <div className="lg:col-span-2 space-y-6">
          {results ? (
            <>
              {/* Spectrum Plot */}
              {results.spectrum_data && (
                <div className="card">
                  <h3 className="text-lg font-bold text-white mb-4">Processed Spectrum</h3>
                  <SpectrumPlot data={results.spectrum_data} />
                </div>
              )}
              
              {/* Results Table */}
              <div className="card">
                <h3 className="text-lg font-bold text-white mb-4">Identification Results</h3>
                <div className="mb-4 p-4 bg-slate-700 rounded-lg">
                  <div className="grid grid-cols-2 gap-4">
                    <div>
                      <p className="text-sm text-slate-400">Analysis ID</p>
                      <p className="text-white font-mono">{results.analysis_id}</p>
                    </div>
                    <div>
                      <p className="text-sm text-slate-400">Sample</p>
                      <p className="text-white">{results.sample_name}</p>
                    </div>
                  </div>
                </div>
                <ResultsTable matches={results.matches} />
              </div>
            </>
          ) : (
            <div className="card flex items-center justify-center h-96">
              <div className="text-center">
                <Upload className="w-16 h-16 mx-auto text-slate-600 mb-4" />
                <p className="text-slate-400">Upload a spectrum and run analysis to see results</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Analysis
