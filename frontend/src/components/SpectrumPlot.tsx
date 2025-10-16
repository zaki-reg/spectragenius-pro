import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

interface SpectrumPlotProps {
  data: {
    wavenumbers: number[]
    intensities: number[]
  }
}

const SpectrumPlot = ({ data }: SpectrumPlotProps) => {
  const chartData = data.wavenumbers.map((wn, idx) => ({
    wavenumber: wn,
    intensity: data.intensities[idx],
  }))
  
  return (
    <div className="w-full h-96">
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={chartData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
          <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
          <XAxis
            dataKey="wavenumber"
            stroke="#94a3b8"
            label={{ value: 'Wavenumber (cm⁻¹)', position: 'insideBottom', offset: -5, fill: '#94a3b8' }}
            reversed
          />
          <YAxis
            stroke="#94a3b8"
            label={{ value: 'Intensity', angle: -90, position: 'insideLeft', fill: '#94a3b8' }}
          />
          <Tooltip
            contentStyle={{
              backgroundColor: '#1e293b',
              border: '1px solid #334155',
              borderRadius: '8px',
              color: '#fff',
            }}
            labelStyle={{ color: '#94a3b8' }}
          />
          <Line
            type="monotone"
            dataKey="intensity"
            stroke="#3b82f6"
            strokeWidth={2}
            dot={false}
            isAnimationActive={false}
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  )
}

export default SpectrumPlot
