import librosa
import numpy as np
import io
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)

class AudioAnalysisService:
    
    def __init__(self):
        self.sample_rate = 22050  # Taxa de amostragem padrão do librosa
    
    def _load_audio_from_bytes(self, audio_data: bytes) -> Tuple[np.ndarray, int]:
        """
        Carrega áudio a partir de bytes usando librosa.
        """
        try:
            # Criar um objeto BytesIO para simular um arquivo
            audio_io = io.BytesIO(audio_data)
            
            # Carregar o áudio
            y, sr = librosa.load(audio_io, sr=self.sample_rate)
            return y, sr
        except Exception as e:
            logger.error(f"Erro ao carregar áudio: {e}")
            raise Exception(f"Erro ao processar áudio: {e}")
    
    def _extract_segment_audio(self, audio_signal: np.ndarray, sample_rate: int, start_time: float, end_time: float) -> np.ndarray:
        """
        Extrai um segmento específico do áudio baseado nos timestamps.
        """
        start_sample = int(start_time * sample_rate)
        end_sample = int(end_time * sample_rate)
        
        # Garantir que os índices estão dentro dos limites
        start_sample = max(0, start_sample)
        end_sample = min(len(audio_signal), end_sample)
        
        return audio_signal[start_sample:end_sample]
    
    def _calculate_rms_energy(self, audio_segment: np.ndarray) -> float:
        """
        Calcula a energia RMS (Root Mean Square) de um segmento de áudio.
        Isso representa a "força" ou volume do áudio.
        """
        if len(audio_segment) == 0:
            return 0.0
        
        # Calcular RMS
        rms = np.sqrt(np.mean(audio_segment ** 2))
        return float(rms)
    
    def _calculate_fundamental_frequency(self, audio_segment: np.ndarray, sample_rate: int) -> float:
        """
        Calcula a frequência fundamental (pitch) de um segmento de áudio.
        """
        if len(audio_segment) == 0:
            return 0.0
        
        try:
            # Usar o algoritmo de detecção de pitch do librosa
            pitches, magnitudes = librosa.piptrack(y=audio_segment, sr=sample_rate, threshold=0.1)
            
            # Extrair o pitch dominante
            pitch_values = []
            for t in range(pitches.shape[1]):
                index = magnitudes[:, t].argmax()
                pitch = pitches[index, t]
                if pitch > 0:
                    pitch_values.append(pitch)
            
            if pitch_values:
                return float(np.median(pitch_values))
            else:
                return 0.0
                
        except Exception as e:
            logger.warning(f"Erro ao calcular pitch: {e}")
            return 0.0
    
    def calculate_delta_pitch(self, audio_data: bytes, start_time: float, end_time: float) -> float:
        """
        Calcula a variação de "intensidade vocal" (combinação de volume e pitch) 
        entre o início e fim de um segmento.
        
        Retorna:
        - Valor positivo: aumentou a intensidade (pessoa se animando/alterando)
        - Valor negativo: diminuiu a intensidade (pessoa se acalmando)
        - Próximo de zero: intensidade constante (pessoa manteve o tom)
        """
        try:
            # Carregar o áudio completo
            audio_signal, sample_rate = self._load_audio_from_bytes(audio_data)
            
            # Extrair o segmento completo
            segment_audio = self._extract_segment_audio(audio_signal, sample_rate, start_time, end_time)
            
            if len(segment_audio) == 0:
                return 0.0
            
            # Definir janelas para início e fim (10% do segmento cada)
            segment_length = len(segment_audio)
            window_size = max(int(0.1 * segment_length), 1000)  # Pelo menos 1000 samples
            
            # Extrair início e fim
            start_window = segment_audio[:window_size]
            end_window = segment_audio[-window_size:]
            
            # Calcular energia RMS para cada janela
            start_energy = self._calculate_rms_energy(start_window)
            end_energy = self._calculate_rms_energy(end_window)
            
            # Calcular pitch para cada janela
            start_pitch = self._calculate_fundamental_frequency(start_window, sample_rate)
            end_pitch = self._calculate_fundamental_frequency(end_window, sample_rate)
            
            # Combinar energia e pitch em uma métrica de "intensidade vocal"
            # Normalizar energia para uma escala similar ao pitch
            energy_weight = 0.7
            pitch_weight = 0.3
            
            if start_energy > 0:
                energy_delta = (end_energy - start_energy) / start_energy
            else:
                energy_delta = 0.0
            
            if start_pitch > 0:
                pitch_delta = (end_pitch - start_pitch) / start_pitch
            else:
                pitch_delta = 0.0
            
            # Combinar as métricas
            delta_pitch = energy_weight * energy_delta + pitch_weight * pitch_delta
            
            # Limitar o valor entre -2 e 2 para evitar outliers extremos
            delta_pitch = max(-2.0, min(2.0, delta_pitch))
            
            logger.debug(f"Segmento {start_time:.2f}-{end_time:.2f}s: "
                        f"energia_inicial={start_energy:.4f}, energia_final={end_energy:.4f}, "
                        f"pitch_inicial={start_pitch:.2f}Hz, pitch_final={end_pitch:.2f}Hz, "
                        f"delta_pitch={delta_pitch:.4f}")
            
            return round(delta_pitch, 4)
            
        except Exception as e:
            logger.error(f"Erro ao calcular delta_pitch para segmento {start_time}-{end_time}s: {e}")
            return 0.0
    
    def calculate_delta_pitch_for_segments(self, audio_data: bytes, segments_timings: List[Tuple[float, float]]) -> List[float]:
        """
        Calcula delta_pitch para múltiplos segmentos de uma vez (mais eficiente).
        
        Args:
            audio_data: bytes do arquivo de áudio
            segments_timings: lista de tuplas (start_time, end_time)
        
        Returns:
            lista de valores delta_pitch para cada segmento
        """
        delta_pitches = []
        
        for start_time, end_time in segments_timings:
            delta_pitch = self.calculate_delta_pitch(audio_data, start_time, end_time)
            delta_pitches.append(delta_pitch)
        
        return delta_pitches
