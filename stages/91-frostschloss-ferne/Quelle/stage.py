"""Kleinteile des Frostschlosses (Ebene 2) neu: Vorsatz, Atlas und Stoffe von stages/2-reifkrone."""
import os, sys
_HIER = os.path.dirname(os.path.realpath(__file__)); _R = os.environ.get('STAGES', os.path.abspath(os.path.join(_HIER, '..', '..'))); __file__ = os.path.join(_R, '2-reifkrone', 'Quelle', 'stage.py')
sys.path.insert(0, os.path.dirname(__file__)); exec(compile(open(__file__).read(), __file__, 'exec')); NAME = 'firnteile'; sys.path.insert(0, _HIER)
